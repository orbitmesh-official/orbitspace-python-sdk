# Generated from resources.py and artifacts.py; do not edit.
from __future__ import annotations
from typing import Any, Generic, TypeVar
from collections.abc import Iterator
from pathlib import Path
from . import models
from .resources import Observation
from .sse import Event, StreamOptions
from .artifacts import Destination, DownloadResult
T = TypeVar("T")

class _Service:
    def __init__(self, runner, service):
        self._runner, self._service = runner, service

class Execution(Generic[T], _Service):
    def get(self, id: str) -> T:
        return self._runner.run(self._service.get(id))
    def watch(self, id: str, *, timeout: float, options: StreamOptions=StreamOptions()) -> Iterator[Event]:
        return self._runner.iterate(self._service.watch(id, timeout=timeout, options=options))
    def observe(self, id: str, *, timeout: float, options: StreamOptions=StreamOptions(), minimum_interval: float=0.5) -> Iterator[Observation[T]]:
        return self._runner.iterate(self._service.observe(id, timeout=timeout, options=options, minimum_interval=minimum_interval))
    def wait(self, id: str, *, timeout: float, options: StreamOptions=StreamOptions()) -> Observation[T]:
        return self._runner.run(self._service.wait(id, timeout=timeout, options=options))

class Tasks(Execution[models.Task]):
    def create(self, body: models.CreateTaskRequest | dict[str, Any]) -> models.Task:
        return self._runner.run(self._service.create(body))
    def get(self, id: str) -> models.Task:
        return self._runner.run(self._service.get(id))
    def pause(self, id: str, body: models.PauseTaskRequest | dict[str, Any]) -> models.Task:
        return self._runner.run(self._service.pause(id, body))
    def resume(self, id: str, body: models.ResumeTaskRequest | dict[str, Any]) -> models.Task:
        return self._runner.run(self._service.resume(id, body))
    def cancel(self, id: str, body: models.CancelTaskRequest | dict[str, Any]) -> models.Task:
        return self._runner.run(self._service.cancel(id, body))
    def retry(self, id: str, body: models.RetryTaskRequest | dict[str, Any]) -> models.Task:
        return self._runner.run(self._service.retry(id, body))
    def input_requests(self, id: str) -> models.ListTaskInputRequestsResponse:
        return self._runner.run(self._service.input_requests(id))
    def get_input(self, id: str) -> models.RunInputRequest:
        return self._runner.run(self._service.get_input(id))
    def reply_input(self, id: str, body: models.ReplyTaskInputRequestRequest | dict[str, Any]) -> models.RunInputRequest:
        return self._runner.run(self._service.reply_input(id, body))

class Invocations(Execution[models.Invocation]):
    def get(self, id: str) -> models.Invocation:
        return self._runner.run(self._service.get(id))
    def create(self, deployment_id: str, body: models.CreateInvocationRequest | dict[str, Any]) -> models.Invocation:
        return self._runner.run(self._service.create(deployment_id, body))
    def cancel(self, id: str, body: models.CancelInvocationRequest | dict[str, Any]) -> models.Invocation:
        return self._runner.run(self._service.cancel(id, body))
    def retry(self, id: str, body: models.RetryInvocationRequest | dict[str, Any]) -> models.Invocation:
        return self._runner.run(self._service.retry(id, body))

class Goals(Execution[models.Goal]):
    def get(self, id: str) -> models.Goal:
        return self._runner.run(self._service.get(id))
    def create(self, body: models.CreateGoalRequest | dict[str, Any]) -> models.Goal:
        return self._runner.run(self._service.create(body))
    def start(self, id: str, body: models.StartGoalRequest | dict[str, Any]) -> models.Goal:
        return self._runner.run(self._service.start(id, body))
    def pause(self, id: str, body: models.PauseGoalRequest | dict[str, Any]) -> models.Goal:
        return self._runner.run(self._service.pause(id, body))
    def resume(self, id: str, body: models.ResumeGoalRequest | dict[str, Any]) -> models.Goal:
        return self._runner.run(self._service.resume(id, body))
    def cancel(self, id: str, body: models.CancelGoalRequest | dict[str, Any]) -> models.Goal:
        return self._runner.run(self._service.cancel(id, body))

class Approvals(_Service):
    def get(self, id: str) -> models.Approval:
        return self._runner.run(self._service.get(id))
    def approve(self, id: str, body: models.ApproveApprovalRequest | dict[str, Any]) -> models.Approval:
        return self._runner.run(self._service.approve(id, body))
    def deny(self, id: str, body: models.DenyApprovalRequest | dict[str, Any]) -> models.Approval:
        return self._runner.run(self._service.deny(id, body))

class Artifacts(_Service):
    def get(self, id: str) -> models.Artifact:
        return self._runner.run(self._service.get(id))
    def download_receipt(self, id: str) -> models.ArtifactDownload:
        return self._runner.run(self._service.download_receipt(id))
    def download_file(self, id: str, destination: str | Path, *, max_bytes: int, timeout: float, destinations: tuple[Destination, ...]=()) -> DownloadResult:
        return self._runner.run(self._service.download_file(id, destination, max_bytes=max_bytes, timeout=timeout, destinations=destinations))
