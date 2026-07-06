from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.connect_descriptor_response_state import ConnectDescriptorResponseState
from ..models.platform import Platform

if TYPE_CHECKING:
    from ..models.connect_descriptor_response_descriptor import ConnectDescriptorResponseDescriptor


T = TypeVar("T", bound="ConnectDescriptorResponse")


@_attrs_define
class ConnectDescriptorResponse:
    """Describes how to finish a connect for `:platform`. OAuth platforms return an `authorizationUrl`; Bluesky returns a
    form schema for the credentials surface.

        Attributes:
            platform (Platform): Supported platforms. `tiktok` is currently in App Review — connect requests return
                `platform_not_enabled` until approval lands.
            state (ConnectDescriptorResponseState): Platform enablement state. `live` is production-ready; `trial` connects
                but the upstream is sandboxed or rate-capped; `pending` rejects `connect` with `platform_not_enabled`.
            descriptor (ConnectDescriptorResponseDescriptor): Provider-specific connect descriptor — OAuth URL for OAuth
                platforms, form schema for credential platforms.
    """

    platform: Platform
    state: ConnectDescriptorResponseState
    descriptor: ConnectDescriptorResponseDescriptor
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        state = self.state.value

        descriptor = self.descriptor.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "state": state,
                "descriptor": descriptor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connect_descriptor_response_descriptor import ConnectDescriptorResponseDescriptor

        d = dict(src_dict)
        platform = Platform(d.pop("platform"))

        state = ConnectDescriptorResponseState(d.pop("state"))

        descriptor = ConnectDescriptorResponseDescriptor.from_dict(d.pop("descriptor"))

        connect_descriptor_response = cls(
            platform=platform,
            state=state,
            descriptor=descriptor,
        )

        connect_descriptor_response.additional_properties = d
        return connect_descriptor_response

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
