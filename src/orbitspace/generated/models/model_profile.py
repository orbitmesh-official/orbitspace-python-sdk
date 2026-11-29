from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_credential_binding import ModelCredentialBinding
    from ..models.model_invocation_config import ModelInvocationConfig
    from ..models.model_request_header import ModelRequestHeader


T = TypeVar("T", bound="ModelProfile")


@_attrs_define
class ModelProfile:
    """ModelProfile is immutable execution routing metadata plus the effective model
    invocation configuration. It never contains a credential value; every
    secret_ref is resolved by the Agent Runtime immediately before the AgentEngine
    invocation starts.

       Attributes:
           engine (str | Unset):
           provider (str | Unset):
           provider_name (str | Unset):
           base_url (str | Unset):
           wire_api (str | Unset):
           credentials (list[ModelCredentialBinding] | Unset):
           request_headers (list[ModelRequestHeader] | Unset):
           model_config (ModelInvocationConfig | Unset): ModelInvocationConfig is shared by Agent defaults, Task overrides
               and the
                effective Run snapshot. reasoning_effort is a provider-advertised identifier
                such as low, xhigh, max, ultra or thinking; OrbitSpace does not freeze the
                provider's evolving vocabulary into a protobuf enum. Empty Task fields
                inherit the Agent/provider default.
           response_state_mode (str | Unset): response_state_mode controls how the Responses Runtime carries context.
                "stateless" resends the durable local transcript and never asks the
                provider to retain a response. "provider_stored" opts into provider-side
                response retention and chains rounds with previous_response_id.
           response_delivery_mode (str | Unset): response_delivery_mode selects how one Responses API round is returned.
                "sse" preserves incremental output. "json" requests one complete response
                for gateways whose streaming terminal event omits authoritative usage.
           max_tool_rounds (int | Unset): max_tool_rounds is an Agent-specific execution budget enforced by the
                Runtime. Zero inherits the Runtime safety ceiling.
    """

    engine: str | Unset = UNSET
    provider: str | Unset = UNSET
    provider_name: str | Unset = UNSET
    base_url: str | Unset = UNSET
    wire_api: str | Unset = UNSET
    credentials: list[ModelCredentialBinding] | Unset = UNSET
    request_headers: list[ModelRequestHeader] | Unset = UNSET
    model_config: ModelInvocationConfig | Unset = UNSET
    response_state_mode: str | Unset = UNSET
    response_delivery_mode: str | Unset = UNSET
    max_tool_rounds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        engine = self.engine

        provider = self.provider

        provider_name = self.provider_name

        base_url = self.base_url

        wire_api = self.wire_api

        credentials: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = []
            for credentials_item_data in self.credentials:
                credentials_item = credentials_item_data.to_dict()
                credentials.append(credentials_item)

        request_headers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.request_headers, Unset):
            request_headers = []
            for request_headers_item_data in self.request_headers:
                request_headers_item = request_headers_item_data.to_dict()
                request_headers.append(request_headers_item)

        model_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_config, Unset):
            model_config = self.model_config.to_dict()

        response_state_mode = self.response_state_mode

        response_delivery_mode = self.response_delivery_mode

        max_tool_rounds = self.max_tool_rounds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if engine is not UNSET:
            field_dict["engine"] = engine
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_name is not UNSET:
            field_dict["provider_name"] = provider_name
        if base_url is not UNSET:
            field_dict["base_url"] = base_url
        if wire_api is not UNSET:
            field_dict["wire_api"] = wire_api
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if request_headers is not UNSET:
            field_dict["request_headers"] = request_headers
        if model_config is not UNSET:
            field_dict["model_config"] = model_config
        if response_state_mode is not UNSET:
            field_dict["response_state_mode"] = response_state_mode
        if response_delivery_mode is not UNSET:
            field_dict["response_delivery_mode"] = response_delivery_mode
        if max_tool_rounds is not UNSET:
            field_dict["max_tool_rounds"] = max_tool_rounds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_credential_binding import ModelCredentialBinding
        from ..models.model_invocation_config import ModelInvocationConfig
        from ..models.model_request_header import ModelRequestHeader

        d = dict(src_dict)
        engine = d.pop("engine", UNSET)

        provider = d.pop("provider", UNSET)

        provider_name = d.pop("provider_name", UNSET)

        base_url = d.pop("base_url", UNSET)

        wire_api = d.pop("wire_api", UNSET)

        _credentials = d.pop("credentials", UNSET)
        credentials: list[ModelCredentialBinding] | Unset = UNSET
        if _credentials is not UNSET:
            credentials = []
            for credentials_item_data in _credentials:
                credentials_item = ModelCredentialBinding.from_dict(
                    credentials_item_data
                )

                credentials.append(credentials_item)

        _request_headers = d.pop("request_headers", UNSET)
        request_headers: list[ModelRequestHeader] | Unset = UNSET
        if _request_headers is not UNSET:
            request_headers = []
            for request_headers_item_data in _request_headers:
                request_headers_item = ModelRequestHeader.from_dict(
                    request_headers_item_data
                )

                request_headers.append(request_headers_item)

        _model_config = d.pop("model_config", UNSET)
        model_config: ModelInvocationConfig | Unset
        if isinstance(_model_config, Unset):
            model_config = UNSET
        else:
            model_config = ModelInvocationConfig.from_dict(_model_config)

        response_state_mode = d.pop("response_state_mode", UNSET)

        response_delivery_mode = d.pop("response_delivery_mode", UNSET)

        max_tool_rounds = d.pop("max_tool_rounds", UNSET)

        model_profile = cls(
            engine=engine,
            provider=provider,
            provider_name=provider_name,
            base_url=base_url,
            wire_api=wire_api,
            credentials=credentials,
            request_headers=request_headers,
            model_config=model_config,
            response_state_mode=response_state_mode,
            response_delivery_mode=response_delivery_mode,
            max_tool_rounds=max_tool_rounds,
        )

        model_profile.additional_properties = d
        return model_profile

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
