from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .group_membership_existence_result import GroupMembershipExistenceResult, GroupMembershipExistenceResultDict


class IsMemberInGroupsResponse(SdkBaseModel):
    results: list[GroupMembershipExistenceResult] = Field(alias="Results")
    """A list containing the results of membership existence checks."""


class IsMemberInGroupsResponseDict(TypedDict):
    results: list[GroupMembershipExistenceResultDict]
