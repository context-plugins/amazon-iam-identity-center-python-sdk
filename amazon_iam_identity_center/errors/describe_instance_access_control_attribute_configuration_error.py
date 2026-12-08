from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeInstanceAccessControlAttributeConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeInstanceAccessControlAttributeConfigurationError:
    def map(self, status_code: int, content: bytes) -> DescribeInstanceAccessControlAttributeConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_instance_access_control_attribute_configuration_error_mapper: Final[
    ErrorMapper[DescribeInstanceAccessControlAttributeConfigurationErrorBody]
] = _DescribeInstanceAccessControlAttributeConfigurationError()
