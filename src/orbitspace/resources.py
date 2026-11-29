from __future__ import annotations
import asyncio
import time
from collections.abc import AsyncIterator
from dataclasses import dataclass
from typing import Any, Generic, TypeVar
from . import models
from ._safety import payload, keyed, versioned, positive
from .errors import DeadlineExceeded
from .sse import Event, StreamOptions, watch

T = TypeVar('T')
ATTENTION = {'waiting_input', 'waiting_approval', 'paused', 'completed', 'failed', 'cancelled'}


def normalize_state(status):
    if not isinstance(status, str):
        return 'unknown'
    for prefix in ['TASK_STATUS_', 'INVOCATION_STATUS_', 'GOAL_STATUS_']:
        status = status.removeprefix(prefix)
    value = status.lower()
    return {'draft':'queued', 'admitted':'queued', 'active':'running', 'planning':'running',
            'provisioning':'running', 'achieved':'completed'}.get(value, value if value in ATTENTION | {'queued','running'} else 'unknown')


@dataclass(frozen=True)
class Observation(Generic[T]):
    resource: T
    state: str
    event: Event | None = None


class Execution(Generic[T]):
    service = ''
    model = None
    event_operation = ''

    def __init__(self, client):
        self.client = client

    async def _call(self, name, model, body=None, **params):
        return await self.client.call(self.service + '_' + name, model, body=body, path_params=params)

    async def get(self, id: str) -> T:
        return await self._call('Get' + self.service.removesuffix('Service').removesuffix('s'), self.model, id=id)

    async def watch(self, id: str, *, timeout: float, options: StreamOptions = StreamOptions()) -> AsyncIterator[Event]:
        stream = watch(self.client, self.event_operation, self.client.event_params(self.event_operation, id), timeout=timeout, options=options)
        try:
            async for event in stream:
                yield event
        finally:
            await stream.aclose()

    async def observe(self, id: str, *, timeout: float, options: StreamOptions = StreamOptions(), minimum_interval: float = 0.5) -> AsyncIterator[Observation[T]]:
        deadline = time.monotonic() + positive(timeout, 'Observation timeout')
        interval = positive(minimum_interval, 'Minimum snapshot interval')
        async def snapshot(event=None):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise DeadlineExceeded('Observation deadline exceeded')
            try:
                resource = await asyncio.wait_for(self.get(id), remaining)
            except TimeoutError:
                raise DeadlineExceeded('Observation deadline exceeded') from None
            return Observation(resource, normalize_state(resource.status), event)
        initial = await snapshot()
        yield initial
        if initial.state in ATTENTION:
            return
        previous = time.monotonic()
        stream = self.watch(id, timeout=max(0.001, deadline-time.monotonic()), options=options)
        try:
            async for event in stream:
                if event.type.endswith('.ready'):
                    continue
                pause = max(0, interval - (time.monotonic() - previous))
                if time.monotonic() + pause >= deadline:
                    raise DeadlineExceeded('Observation deadline exceeded')
                await asyncio.sleep(pause)
                result = await snapshot(event)
                previous = time.monotonic()
                yield result
                if result.state in ATTENTION:
                    return
        finally:
            await stream.aclose()

    async def wait(self, id: str, *, timeout: float, options: StreamOptions = StreamOptions()) -> Observation[T]:
        stream = self.observe(id, timeout=timeout, options=options)
        try:
            async for result in stream:
                if result.state in ATTENTION:
                    return result
        finally:
            await stream.aclose()
        raise DeadlineExceeded('Execution observation ended without an intervention or terminal state')


class Tasks(Execution[models.Task]):
    service, model, event_operation = 'TaskService', models.Task, 'TaskService_ListTaskEvents'

    async def create(self, body: models.CreateTaskRequest | dict[str, Any]) -> models.Task:
        data = payload(body); keyed(data)
        return await self._call('CreateTask', models.Task, data)

    async def get(self, id: str) -> models.Task:
        return await self._call('GetTask', models.Task, id=id)

    async def pause(self, id: str, body: models.PauseTaskRequest | dict[str, Any]) -> models.Task:
        data = payload(body); versioned(data)
        return await self._call('PauseTask', models.Task, data, id=id)

    async def resume(self, id: str, body: models.ResumeTaskRequest | dict[str, Any]) -> models.Task:
        data = payload(body); versioned(data)
        return await self._call('ResumeTask', models.Task, data, id=id)

    async def cancel(self, id: str, body: models.CancelTaskRequest | dict[str, Any]) -> models.Task:
        data = payload(body); versioned(data)
        return await self._call('CancelTask', models.Task, data, id=id)

    async def retry(self, id: str, body: models.RetryTaskRequest | dict[str, Any]) -> models.Task:
        data = payload(body); versioned(data)
        return await self._call('RetryTask', models.Task, data, id=id)

    async def input_requests(self, id: str) -> models.ListTaskInputRequestsResponse:
        return await self._call('ListTaskInputRequests', models.ListTaskInputRequestsResponse, id=id)

    async def get_input(self, id: str) -> models.RunInputRequest:
        return await self._call('GetTaskInputRequest', models.RunInputRequest, id=id)

    async def reply_input(self, id: str, body: models.ReplyTaskInputRequestRequest | dict[str, Any]) -> models.RunInputRequest:
        data = payload(body); keyed(data); versioned(data)
        return await self._call('ReplyTaskInputRequest', models.RunInputRequest, data, id=id)


class Invocations(Execution[models.Invocation]):
    service, model, event_operation = 'ApplicationService', models.Invocation, 'ApplicationService_ListInvocationEvents'

    async def get(self, id: str) -> models.Invocation:
        return await self._call('GetInvocation', models.Invocation, id=id)

    async def create(self, deployment_id: str, body: models.CreateInvocationRequest | dict[str, Any]) -> models.Invocation:
        data = payload(body); keyed(data)
        return await self._call('CreateInvocation', models.Invocation, data, deployment_id=deployment_id)

    async def cancel(self, id: str, body: models.CancelInvocationRequest | dict[str, Any]) -> models.Invocation:
        data = payload(body); versioned(data)
        return await self._call('CancelInvocation', models.Invocation, data, id=id)

    async def retry(self, id: str, body: models.RetryInvocationRequest | dict[str, Any]) -> models.Invocation:
        data = payload(body); versioned(data)
        return await self._call('RetryInvocation', models.Invocation, data, id=id)


class Goals(Execution[models.Goal]):
    service, model, event_operation = 'AutonomyService', models.Goal, 'AutonomyService_ListGoalEvents'

    async def get(self, id: str) -> models.Goal:
        return await self._call('GetGoal', models.Goal, id=id)

    async def create(self, body: models.CreateGoalRequest | dict[str, Any]) -> models.Goal:
        return await self._call('CreateGoal', models.Goal, payload(body))

    async def start(self, id: str, body: models.StartGoalRequest | dict[str, Any]) -> models.Goal:
        data = payload(body); versioned(data)
        return await self._call('StartGoal', models.Goal, data, id=id)

    async def pause(self, id: str, body: models.PauseGoalRequest | dict[str, Any]) -> models.Goal:
        data = payload(body); versioned(data)
        return await self._call('PauseGoal', models.Goal, data, id=id)

    async def resume(self, id: str, body: models.ResumeGoalRequest | dict[str, Any]) -> models.Goal:
        data = payload(body); versioned(data)
        return await self._call('ResumeGoal', models.Goal, data, id=id)

    async def cancel(self, id: str, body: models.CancelGoalRequest | dict[str, Any]) -> models.Goal:
        data = payload(body); versioned(data)
        return await self._call('CancelGoal', models.Goal, data, id=id)


class Approvals:
    def __init__(self, client):
        self.client = client

    async def get(self, id: str) -> models.Approval:
        return await self.client.call('ApprovalService_GetApproval', models.Approval, path_params={'id':id})

    async def approve(self, id: str, body: models.ApproveApprovalRequest | dict[str, Any]) -> models.Approval:
        return await self.client.call('ApprovalService_ApproveApproval', models.Approval, body=payload(body), path_params={'id':id})

    async def deny(self, id: str, body: models.DenyApprovalRequest | dict[str, Any]) -> models.Approval:
        return await self.client.call('ApprovalService_DenyApproval', models.Approval, body=payload(body), path_params={'id':id})
