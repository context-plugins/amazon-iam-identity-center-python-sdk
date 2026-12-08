from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTrustedTokenIssuersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTrustedTokenIssuersError:
    def map(self, status_code: int, content: bytes) -> ListTrustedTokenIssuersErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_trusted_token_issuers_error_mapper: Final[
    ErrorMapper[ListTrustedTokenIssuersErrorBody]
] = _ListTrustedTokenIssuersError()
