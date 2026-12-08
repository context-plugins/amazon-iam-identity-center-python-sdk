from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInlinePolicyForPermissionSetResponse(SdkBaseModel):
    inline_policy: Optional[str] = Field(default=UNSET, alias="InlinePolicy")
    """The inline policy that is attached to the permission set. For Length Constraints, if a valid ARN is provided for
    a permission set, it is possible for an empty inline policy to be returned."""


class GetInlinePolicyForPermissionSetResponseDict(TypedDict):
    inline_policy: NotRequired[str]
