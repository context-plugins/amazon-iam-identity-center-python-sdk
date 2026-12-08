from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .email import Email, EmailDict
from .enums.user_status import UserStatusOrStr
from .external_id import ExternalId, ExternalIdDict
from .name import Name, NameDict
from .phone_number import PhoneNumber, PhoneNumberDict
from .photo import Photo, PhotoDict
from .role import Role, RoleDict


class User(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    user_id: str = Field(alias="UserId")
    """The identifier for a user in the identity store."""

    user_arn: str = Field(alias="UserArn")
    """The Amazon Resource Name (ARN) of the user in the identity store. For example,
    arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""

    revision: str = Field(alias="Revision")
    """The current revision of the user in the identity store. This value changes each time the user is modified. You
    can provide it as the Revision parameter of an UpdateUser or DeleteUser request to make the operation conditional on
    the user not having changed. Treat this value as an opaque token: don't parse it or rely on its format or
    ordering."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """A unique string used to identify the user. The length limit is 128 characters. This value can consist of letters,
    accented characters, symbols, numbers, and punctuation. This value is specified at the time the user is created and
    stored as an attribute of the user object in the identity store."""

    external_ids: Optional[list[ExternalId]] = Field(default=UNSET, alias="ExternalIds")
    """A list of ExternalId objects that contains the identifiers issued to this resource by an external identity
    provider."""

    name: Optional[Name] = Field(default=UNSET, alias="Name")
    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """A string containing the name of the user that is formatted for display when the user is referenced. For example,
    "John Doe." Prefix search supports a maximum of 1,000 characters for the string."""

    nick_name: Optional[str] = Field(default=UNSET, alias="NickName")
    """A string containing an alternate name for the user."""

    profile_url: Optional[str] = Field(default=UNSET, alias="ProfileUrl")
    """A string containing a URL that might be associated with the user."""

    emails: Optional[list[Email]] = Field(default=UNSET, alias="Emails")
    """A list of Email objects containing email addresses associated with the user."""

    addresses: Optional[list[Address]] = Field(default=UNSET, alias="Addresses")
    """A list of Address objects containing addresses associated with the user."""

    phone_numbers: Optional[list[PhoneNumber]] = Field(default=UNSET, alias="PhoneNumbers")
    """A list of PhoneNumber objects containing phone numbers associated with the user."""

    user_type: Optional[str] = Field(default=UNSET, alias="UserType")
    """A string indicating the type of user. Possible values are left unspecified. The value can vary based on your
    specific use case."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """A string containing the title of the user. Possible values are left unspecified. The value can vary based on your
    specific use case."""

    preferred_language: Optional[str] = Field(default=UNSET, alias="PreferredLanguage")
    """A string containing the preferred language of the user. For example, "American English" or "en-us."
    """

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """A string containing the geographical region or location of the user."""

    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """A string containing the time zone of the user."""

    user_status: Optional[UserStatusOrStr] = Field(default=UNSET, alias="UserStatus")
    """The current status of the user account."""

    photos: Optional[list[Photo]] = Field(default=UNSET, alias="Photos")
    """A list of photos associated with the user. Users can have up to 3 photos with metadata including type, display
    name, and primary designation."""

    website: Optional[str] = Field(default=UNSET, alias="Website")
    """The user's personal website or blog URL. This field stores website information for personal or professional
    use."""

    birthdate: Optional[str] = Field(default=UNSET, alias="Birthdate")
    """The user's birthdate in YYYY-MM-DD format. This field stores personal birthdate information for the user."""

    roles: Optional[list[Role]] = Field(default=UNSET, alias="Roles")
    """A list of Role objects containing roles associated with the user."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time the user was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier of the user or system that created the user."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time the user was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="UpdatedBy")
    """The identifier of the user or system that last updated the user."""

    extensions: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="Extensions")
    """A map of explicitly requested attribute extensions associated with the user. Not populated if the user has no
    requested extensions."""


class UserDict(TypedDict):
    identity_store_id: str
    user_id: str
    user_arn: str
    revision: str
    user_name: NotRequired[str]
    external_ids: NotRequired[list[ExternalIdDict]]
    name: NotRequired[NameDict]
    display_name: NotRequired[str]
    nick_name: NotRequired[str]
    profile_url: NotRequired[str]
    emails: NotRequired[list[EmailDict]]
    addresses: NotRequired[list[AddressDict]]
    phone_numbers: NotRequired[list[PhoneNumberDict]]
    user_type: NotRequired[str]
    title: NotRequired[str]
    preferred_language: NotRequired[str]
    locale: NotRequired[str]
    timezone: NotRequired[str]
    user_status: NotRequired[UserStatusOrStr]
    photos: NotRequired[list[PhotoDict]]
    website: NotRequired[str]
    birthdate: NotRequired[str]
    roles: NotRequired[list[RoleDict]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    extensions: NotRequired[dict[str, dict[str, Any]]]
