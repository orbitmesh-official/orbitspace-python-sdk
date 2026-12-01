import asyncio
import hashlib
import json
from pathlib import Path
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
import httpx
from orbitspace import (OrbitSpaceClient, AsyncOrbitSpaceClient, ClientCredentials,
    ApiError, TransportError, DeadlineExceeded, StreamOptions, Destination, UNSET)
from orbitspace import models
from orbitspace.sse import Parser
from orbitspace.client import OPERATIONS
from orbitspace._safety import secure_url
from orbitspace.generated.api.task_service import task_service_get_task


class Chunks(httpx.AsyncByteStream):
    def __init__(self, chunks, stall=False):
        self.chunks, self.stall, self.closed = chunks, stall, False

    async def __aiter__(self):
        for chunk in self.chunks:
            yield chunk
        if self.stall:
            await asyncio.sleep(60)

    async def aclose(self):
        self.closed = True


class ModelsTests(unittest.TestCase):
    def test_wire_values_preserve_unknown_enums_null_empty_and_large_versions(self):
        value = models.ReplyTaskInputRequestRequest(expected_state_version='18446744073709551615', response=None, artifact_ids=[])
        self.assertEqual(value.to_dict(), {'expected_state_version':'18446744073709551615','response':None,'artifact_ids':[]})
        self.assertNotIn('response', models.ReplyTaskInputRequestRequest().to_dict())
        task = models.Task.from_dict({'status':'FUTURE_STATE','state_version':'9007199254740993','future':{'v':None}})
        self.assertEqual(task.status, 'FUTURE_STATE')
        self.assertEqual(task.to_dict()['state_version'], '9007199254740993')
        self.assertEqual(task.to_dict()['future'], {'v':None})

    def test_parser_bom_split_utf8_crlf_and_multiline(self):
        p = Parser(4096)
        data = '\ufeffid: 9007199254740993\r\nevent: progress\rdata: 你\rdata: 好\r\n\r\n'.encode()
        events = [e for byte in data for e in p.feed(bytes([byte]))]
        self.assertEqual(len(events), 1)
        self.assertEqual((events[0].id, events[0].type, events[0].data), ('9007199254740993','progress','你\n好'))
        p.finish()

    def test_parser_does_not_dispatch_partial_frames(self):
        p=Parser(4096);self.assertEqual(list(p.feed(b'id: x\ndata: partial')),[]);p.finish()
        p=Parser(4096)
        with self.assertRaises(TransportError): list(p.feed(b'\xff'))
        p=Parser(1024)
        with self.assertRaises(TransportError): list(p.feed(b'data: '+b'x'*1025))

    def test_invalid_urls_are_rejected_without_contacting_network(self):
        for value in ['garbage','ftp://example.com','http://example.com','https://user:pw@example.com','https://example.com/#secret']:
            with self.assertRaises(ValueError): secure_url(value)
        self.assertEqual(secure_url('http://127.0.0.1:4321').host, '127.0.0.1')

    def test_sync_helpers_and_generated_operations_share_transport(self):
        calls=[]
        def handler(request):
            calls.append(request)
            self.assertEqual(request.headers['authorization'], 'Bearer test-token')
            self.assertEqual(request.headers['x-orbitspace-tenant'], 'tenant')
            self.assertNotIn('cookie',request.headers)
            return httpx.Response(200,json={'id':'t','status':'completed'},headers={'set-cookie':'secret=x'})
        with OrbitSpaceClient(token='test-token',tenant_id='tenant',transport=httpx.MockTransport(handler)) as client:
            self.assertEqual(client.tasks.get('t').id,'t')
            self.assertEqual(task_service_get_task.sync(client=client.api,id='t').id,'t')
            self.assertEqual(client.tasks.wait('t',timeout=1).state,'completed')
            runner=client._runner
        self.assertFalse(runner.thread.is_alive())
        self.assertEqual(len(calls),3)


class AsyncTests(unittest.IsolatedAsyncioTestCase):
    async def test_native_and_helper_boundaries_and_error_normalization(self):
        seen=[]
        def handler(request):
            seen.append(request)
            if request.url.path.endswith('bad'):
                return httpx.Response(400,json={'code':400,'reason':'VALIDATION_FAILED','request_id':'body-id'},headers={'x-request-id':'header-id'})
            return httpx.Response(200,json={'id':'t','status':'FUTURE_STATE'},headers={'set-cookie':'a=b'})
        async with AsyncOrbitSpaceClient(token='token',transport=httpx.MockTransport(handler)) as c:
            self.assertEqual((await task_service_get_task.asyncio(client=c.api,id='t')).status,'FUTURE_STATE')
            with self.assertRaises(ApiError) as found: await c.tasks.get('bad')
            self.assertEqual((found.exception.status,found.exception.code,found.exception.request_id),(400,'VALIDATION_FAILED','header-id'))
            self.assertNotIn('VALIDATION_FAILED',str(found.exception))
            for url in ['https://attacker.invalid/api/v1/tasks','https://api.orbitspace.dev/api/v10/tasks','https://api.orbitspace.dev/api/v1/%252e%252e/private']:
                with self.assertRaises(ValueError): await c.http.get(url)
            self.assertNotIn('cookie',seen[-1].headers)
        self.assertEqual(len(seen),2)

    async def test_retries_are_bounded_and_writes_never_replayed(self):
        counts={'GET':0,'POST':0}
        def handler(r):
            counts[r.method]+=1
            return httpx.Response(503,json={'error':{'code':'TEMPORARY'}},headers={'retry-after':'0'})
        async with AsyncOrbitSpaceClient(token='t',max_retries=1,transport=httpx.MockTransport(handler)) as c:
            with self.assertRaises(ApiError) as error: await c.tasks.get('t')
            self.assertEqual(error.exception.code,'TEMPORARY')
            with self.assertRaises(ApiError): await c.tasks.create({'idempotency_key':'job','input':'hello'})
        self.assertEqual(counts,{'GET':2,'POST':1})

    async def test_write_validation_and_canonical_reply_path(self):
        calls=[]
        def handler(r):
            calls.append(r)
            return httpx.Response(200,json={'id':'i'})
        async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(handler)) as c:
            with self.assertRaises(ValueError): await c.tasks.create({'input':'x'})
            with self.assertRaises(ValueError): await c.tasks.resume('t',{'expected_state_version':1})
            with self.assertRaises(ValueError): await c.tasks.reply_input('i',{'idempotency_key':'j','expected_state_version':'01'})
            await c.tasks.reply_input('i',models.ReplyTaskInputRequestRequest(idempotency_key='reply',expected_state_version='9007199254740993',response=None))
        self.assertEqual(len(calls),1)
        self.assertEqual(calls[0].url.path,'/api/v1/input-requests/i:reply')
        self.assertIsNone(json.loads(calls[0].content)['response'])

    async def test_request_deadline_includes_body_and_byte_limit(self):
        stream=Chunks([b'{'],stall=True)
        async with AsyncOrbitSpaceClient(token='t',timeout=.05,transport=httpx.MockTransport(lambda r:httpx.Response(200,stream=stream))) as c:
            with self.assertRaises(DeadlineExceeded): await c.tasks.get('t')
        self.assertTrue(stream.closed)
        async with AsyncOrbitSpaceClient(token='t',max_response_bytes=16,transport=httpx.MockTransport(lambda r:httpx.Response(200,content=b'x'*20))) as c:
            with self.assertRaises(TransportError): await c.tasks.get('t')

    async def test_recovery_uses_committed_cursor_not_last_observed(self):
        headers=[];committed='7'
        def handler(r):
            headers.append(r.headers.get('last-event-id'))
            data=b'id: 8\ndata: first\n\nid: 9\ndata: incomplete' if len(headers)==1 else b'id: 9\ndata: second\n\n'
            return httpx.Response(200,headers={'content-type':'text/event-stream'},stream=Chunks([data]))
        async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(handler)) as c:
            stream=c.tasks.watch('t',timeout=2,options=StreamOptions(after='1',committed_cursor=lambda:committed,max_reconnects=1))
            self.assertEqual((await anext(stream)).id,'8')
            committed='8'
            self.assertEqual((await anext(stream)).data,'second')
            await stream.aclose()
        self.assertEqual(headers,['7','8'])

    async def test_sse_handshake_network_failures_use_the_reconnect_budget(self):
        calls=[]
        def handler(r):
            calls.append(r)
            if len(calls)==1:
                raise httpx.ConnectError('private transport diagnostics',request=r)
            return httpx.Response(200,headers={'content-type':'text/event-stream'},stream=Chunks([b'data: recovered\n\n']))
        async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(handler)) as c:
            stream=c.tasks.watch('t',timeout=1,options=StreamOptions(max_reconnects=1))
            self.assertEqual((await anext(stream)).data,'recovered')
            await stream.aclose()
        self.assertEqual(len(calls),2)

    async def test_history_gaps_and_wrong_content_type_do_not_reconnect(self):
        for response in [lambda:httpx.Response(410,json={'code':'HISTORY_GAP'}),lambda:httpx.Response(200,headers={'content-type':'application/json'},content=b'{}')]:
            calls=[]
            def handler(r): calls.append(r);return response()
            async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(handler)) as c:
                with self.assertRaises((ApiError,TransportError)):
                    await anext(c.tasks.watch('t',timeout=1))
            self.assertEqual(len(calls),1)

    async def test_sse_deadline_and_cancellation_close_active_body(self):
        for cancel in [False,True]:
            stream=Chunks([],stall=True)
            async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(lambda r:httpx.Response(200,headers={'content-type':'text/event-stream'},stream=stream))) as c:
                iterator=c.tasks.watch('t',timeout=.05 if not cancel else 60)
                task=asyncio.create_task(anext(iterator))
                if cancel:
                    await asyncio.sleep(.01);task.cancel()
                with self.assertRaises(asyncio.CancelledError if cancel else DeadlineExceeded): await task
                await iterator.aclose()
            self.assertTrue(stream.closed)

    async def test_observation_no_idle_poll_and_waiting_input_is_not_success(self):
        gets=[]
        stream=Chunks([b'event: task.changed\ndata: {}\n\n'],stall=True)
        def handler(r):
            if r.url.path.endswith('/events'):
                return httpx.Response(200,headers={'content-type':'text/event-stream'},stream=stream)
            gets.append(r)
            return httpx.Response(200,json={'id':'t','status':'running' if len(gets)==1 else 'waiting_input'})
        async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(handler)) as c:
            result=await c.tasks.wait('t',timeout=1)
            self.assertEqual(result.state,'waiting_input')
        self.assertEqual(len(gets),2)
        self.assertTrue(stream.closed)

    async def test_oauth_singleflight_and_cancelled_waiter(self):
        calls=[]
        async def handler(r):
            calls.append(r);await asyncio.sleep(.03)
            return httpx.Response(200,json={'access_token':'oauth-secret','token_type':'Bearer','expires_in':3600})
        provider=ClientCredentials('https://issuer.invalid/token','client',client_secret='secret',transport=httpx.MockTransport(handler))
        first=asyncio.create_task(provider.token());second=asyncio.create_task(provider.token())
        await asyncio.sleep(.005);first.cancel()
        with self.assertRaises(asyncio.CancelledError): await first
        self.assertEqual(await second,'oauth-secret')
        self.assertEqual(await provider.token(),'oauth-secret')
        self.assertEqual(len(calls),1)
        self.assertNotIn('oauth-secret',repr(provider))
        await provider.aclose()

    async def test_oauth_missing_expiry_invalidation_and_private_key_jwt(self):
        calls=[];assertions=[]
        stale_started=asyncio.Event();release_stale=asyncio.Event()
        async def handler(r):
            calls.append(r)
            sequence=len(calls)
            if sequence==3:
                stale_started.set()
                await release_stale.wait()
            return httpx.Response(200,json={'access_token':'token-'+str(sequence),'token_type':'Bearer'})
        provider=ClientCredentials('https://issuer.invalid/token','client',method='private_key_jwt',assertion=lambda audience:assertions.append(audience) or 'signed-jwt',transport=httpx.MockTransport(handler))
        try:
            self.assertEqual(await provider.token(),'token-1')
            self.assertEqual(await provider.token(),'token-2')
            first=asyncio.create_task(provider.token())
            await asyncio.wait_for(stale_started.wait(),20)
            provider.invalidate()
            # Complete the current generation before the stale response. Tokens
            # without expires_in must not be reused after issuance completes.
            self.assertEqual(await provider.token(),'token-4')
            release_stale.set()
            self.assertEqual(await first,'token-5')
            self.assertEqual(assertions,['https://issuer.invalid/token']*5)
            self.assertNotIn('authorization',calls[0].headers)
            self.assertIn(b'client_assertion=signed-jwt',calls[0].content)
        finally:
            release_stale.set()
            await provider.aclose()

    async def test_artifact_download_credentials_hash_atomicity_and_redaction(self):
        payload=b'hello';checksum=hashlib.sha256(payload).hexdigest();seen=[]
        expiry=(datetime.now(timezone.utc)+timedelta(minutes=1)).isoformat()
        receipt={'url':'https://files.invalid/allowed/x?signature=SECRET_CAPABILITY','size_bytes':'5','checksum_sha256':checksum,'expires_at':expiry,'content_type':'text/plain'}
        def api(r): return httpx.Response(200,json=receipt)
        def download(r):
            seen.append(r);self.assertNotIn('authorization',r.headers);self.assertNotIn('x-orbitspace-tenant',r.headers);self.assertNotIn('cookie',r.headers)
            return httpx.Response(200,stream=Chunks([payload]))
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'result';target.write_bytes(b'original')
            async with AsyncOrbitSpaceClient(token='t',tenant_id='tenant',transport=httpx.MockTransport(api),download_transport=httpx.MockTransport(download)) as c:
                with self.assertRaises(ValueError): await c.artifacts.download_file('a',target,max_bytes=10,timeout=1)
                options={'max_bytes':10,'timeout':1,'destinations':(Destination('https://files.invalid','/allowed'),)}
                result=await c.artifacts.download_file('a',target,**options)
                self.assertEqual((result.size_bytes,target.read_bytes()),(5,b'hello'))
                receipt['checksum_sha256']='0'*64
                with self.assertRaises(TransportError) as error: await c.artifacts.download_file('a',target,**options)
                self.assertNotIn('SECRET_CAPABILITY',str(error.exception))
                self.assertEqual(target.read_bytes(),b'hello')
                self.assertEqual(list(Path(d).iterdir()),[target])
                receipt['url']='https://files.invalid/allowed-evil/x'
                with self.assertRaises(ValueError): await c.artifacts.download_file('a',target,**options)
        self.assertEqual(len(seen),2)

    async def test_artifact_timeout_preserves_existing_file_and_cleans_staging(self):
        stream=Chunks([],stall=True)
        receipt={'url':'https://api.orbitspace.dev/api/v1/artifact-downloads/x','size_bytes':'1','checksum_sha256':'0'*64,'expires_at':(datetime.now(timezone.utc)+timedelta(minutes=1)).isoformat()}
        with tempfile.TemporaryDirectory() as d:
            target=Path(d)/'out';target.write_bytes(b'old')
            async with AsyncOrbitSpaceClient(token='t',transport=httpx.MockTransport(lambda r:httpx.Response(200,json=receipt)),download_transport=httpx.MockTransport(lambda r:httpx.Response(200,stream=stream))) as c:
                with self.assertRaises(DeadlineExceeded): await c.artifacts.download_file('a',target,max_bytes=10,timeout=.05)
            self.assertEqual(target.read_bytes(),b'old');self.assertEqual(len(list(Path(d).iterdir())),1)
        self.assertTrue(stream.closed)


class SyncStreamTests(unittest.TestCase):
    def test_sync_stream_is_typed_driven_and_closes_on_early_stop(self):
        body=Chunks([b'id: 1\ndata: hello\n\n'],stall=True)
        with OrbitSpaceClient(token='t',transport=httpx.MockTransport(lambda r:httpx.Response(200,headers={'content-type':'text/event-stream'},stream=body))) as c:
            stream=c.tasks.watch('t',timeout=1)
            self.assertEqual(next(stream).data,'hello')
            stream.close()
            self.assertTrue(body.closed)
        self.assertFalse(c._runner.thread.is_alive())
