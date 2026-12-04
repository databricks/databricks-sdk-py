# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from datetime import timedelta
from enum import Enum
from typing import Dict, List, Any, Iterator, Callable, Optional

from google.protobuf.timestamp_pb2 import Timestamp

import time
import random
import logging

from ..errors import OperationFailed
from databricks.sdk.service._internal import (
    _enum,
    _escape_path_parameter,
    _from_dict,
    _int64,
    _repeated_dict,
    _repeated_enum,
    _repeated_int64,
    _timestamp,
    Wait,
)
from databricks.sdk.common.types.fieldmask import FieldMask


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AccessRequestDestinations:
    """The notification destinations that receive access requests for a Unity Catalog securable. A
    securable without destinations of its own uses its owner's email when default owner email
    destinations are on; otherwise it inherits the destinations of its nearest parent that has any."""

    securable: Securable
    """The securable for which the access request destinations are being modified or read."""

    are_any_destinations_hidden: Optional[bool] = None
    """Indicates whether any destinations are hidden from the caller due to a lack of permissions. This
    value is true if the caller does not have permission to see all destinations."""

    destination_source_securable: Optional[Securable] = None
    """The source securable from which the destinations are inherited. Either the same value as
    securable (if destination is set directly on the securable) or the nearest parent securable with
    destinations set."""

    destinations: Optional[List[NotificationDestination]] = None
    """The access request destinations for the securable."""

    full_name: Optional[str] = None
    """The full name of the securable, repeated from **securable**."""

    securable_type: Optional[str] = None
    """The type of the securable, repeated from **securable** as a plain string."""

    url_configuration: Optional[UrlConfiguration] = None
    """The access request URLs shared by every workspace in the metastore. Only set when the securable
    is a metastore. These URLs are used when neither the requested securable nor its parents have an
    explicit destination or a default owner email destination, and they take precedence over
    metastore destinations.
    
    A **dynamic_url** and default owner email destinations cannot both be on: saving one turns the
    other off. Saving a **dynamic_url** while they are on requires a metastore admin.
    
    Setting this field removes the metastore destinations in this workspace. The first save also
    removes the metastore URL destinations of other workspaces. Once set, the configuration can be
    cleared but not removed."""

    def as_dict(self) -> dict:
        """Serializes the AccessRequestDestinations into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.are_any_destinations_hidden is not None:
            body["are_any_destinations_hidden"] = self.are_any_destinations_hidden
        if self.destination_source_securable:
            body["destination_source_securable"] = self.destination_source_securable.as_dict()
        if self.destinations:
            body["destinations"] = [v.as_dict() for v in self.destinations]
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.securable:
            body["securable"] = self.securable.as_dict()
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.url_configuration:
            body["url_configuration"] = self.url_configuration.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccessRequestDestinations into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.are_any_destinations_hidden is not None:
            body["are_any_destinations_hidden"] = self.are_any_destinations_hidden
        if self.destination_source_securable:
            body["destination_source_securable"] = self.destination_source_securable
        if self.destinations:
            body["destinations"] = self.destinations
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.securable:
            body["securable"] = self.securable
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.url_configuration:
            body["url_configuration"] = self.url_configuration
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccessRequestDestinations:
        """Deserializes the AccessRequestDestinations from a dictionary."""
        return cls(
            are_any_destinations_hidden=d.get("are_any_destinations_hidden", None),
            destination_source_securable=_from_dict(d, "destination_source_securable", Securable),
            destinations=_repeated_dict(d, "destinations", NotificationDestination),
            full_name=d.get("full_name", None),
            securable=_from_dict(d, "securable", Securable),
            securable_type=d.get("securable_type", None),
            url_configuration=_from_dict(d, "url_configuration", UrlConfiguration),
        )


@dataclass
class AccountsCreateMetastoreAssignmentResponse:
    """The metastore assignment was successfully created."""

    def as_dict(self) -> dict:
        """Serializes the AccountsCreateMetastoreAssignmentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsCreateMetastoreAssignmentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsCreateMetastoreAssignmentResponse:
        """Deserializes the AccountsCreateMetastoreAssignmentResponse from a dictionary."""
        return cls()


@dataclass
class AccountsCreateMetastoreResponse:
    metastore_info: Optional[MetastoreInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsCreateMetastoreResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsCreateMetastoreResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsCreateMetastoreResponse:
        """Deserializes the AccountsCreateMetastoreResponse from a dictionary."""
        return cls(metastore_info=_from_dict(d, "metastore_info", MetastoreInfo))


@dataclass
class AccountsCreateStorageCredentialInfo:
    credential_info: Optional[StorageCredentialInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsCreateStorageCredentialInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsCreateStorageCredentialInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsCreateStorageCredentialInfo:
        """Deserializes the AccountsCreateStorageCredentialInfo from a dictionary."""
        return cls(credential_info=_from_dict(d, "credential_info", StorageCredentialInfo))


@dataclass
class AccountsDeleteMetastoreAssignmentResponse:
    """The metastore assignment was successfully deleted."""

    def as_dict(self) -> dict:
        """Serializes the AccountsDeleteMetastoreAssignmentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsDeleteMetastoreAssignmentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsDeleteMetastoreAssignmentResponse:
        """Deserializes the AccountsDeleteMetastoreAssignmentResponse from a dictionary."""
        return cls()


@dataclass
class AccountsDeleteMetastoreResponse:
    """The metastore was successfully deleted."""

    def as_dict(self) -> dict:
        """Serializes the AccountsDeleteMetastoreResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsDeleteMetastoreResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsDeleteMetastoreResponse:
        """Deserializes the AccountsDeleteMetastoreResponse from a dictionary."""
        return cls()


@dataclass
class AccountsDeleteStorageCredentialResponse:
    """The storage credential was successfully deleted."""

    def as_dict(self) -> dict:
        """Serializes the AccountsDeleteStorageCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsDeleteStorageCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsDeleteStorageCredentialResponse:
        """Deserializes the AccountsDeleteStorageCredentialResponse from a dictionary."""
        return cls()


@dataclass
class AccountsGetMetastoreResponse:
    """The metastore was successfully returned."""

    metastore_info: Optional[MetastoreInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsGetMetastoreResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsGetMetastoreResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsGetMetastoreResponse:
        """Deserializes the AccountsGetMetastoreResponse from a dictionary."""
        return cls(metastore_info=_from_dict(d, "metastore_info", MetastoreInfo))


@dataclass
class AccountsListMetastoresResponse:
    """Metastores were returned successfully."""

    metastores: Optional[List[MetastoreInfo]] = None
    """An array of metastore information objects."""

    def as_dict(self) -> dict:
        """Serializes the AccountsListMetastoresResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastores:
            body["metastores"] = [v.as_dict() for v in self.metastores]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsListMetastoresResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastores:
            body["metastores"] = self.metastores
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsListMetastoresResponse:
        """Deserializes the AccountsListMetastoresResponse from a dictionary."""
        return cls(metastores=_repeated_dict(d, "metastores", MetastoreInfo))


@dataclass
class AccountsMetastoreAssignment:
    """The workspace metastore assignment was successfully returned."""

    metastore_assignment: Optional[MetastoreAssignment] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsMetastoreAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastore_assignment:
            body["metastore_assignment"] = self.metastore_assignment.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsMetastoreAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastore_assignment:
            body["metastore_assignment"] = self.metastore_assignment
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsMetastoreAssignment:
        """Deserializes the AccountsMetastoreAssignment from a dictionary."""
        return cls(metastore_assignment=_from_dict(d, "metastore_assignment", MetastoreAssignment))


@dataclass
class AccountsStorageCredentialInfo:
    """The storage credential was successfully retrieved."""

    credential_info: Optional[StorageCredentialInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsStorageCredentialInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsStorageCredentialInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsStorageCredentialInfo:
        """Deserializes the AccountsStorageCredentialInfo from a dictionary."""
        return cls(credential_info=_from_dict(d, "credential_info", StorageCredentialInfo))


@dataclass
class AccountsUpdateMetastoreAssignmentResponse:
    """The metastore assignment was successfully updated."""

    def as_dict(self) -> dict:
        """Serializes the AccountsUpdateMetastoreAssignmentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsUpdateMetastoreAssignmentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsUpdateMetastoreAssignmentResponse:
        """Deserializes the AccountsUpdateMetastoreAssignmentResponse from a dictionary."""
        return cls()


@dataclass
class AccountsUpdateMetastoreResponse:
    """The metastore update request succeeded."""

    metastore_info: Optional[MetastoreInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsUpdateMetastoreResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsUpdateMetastoreResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastore_info:
            body["metastore_info"] = self.metastore_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsUpdateMetastoreResponse:
        """Deserializes the AccountsUpdateMetastoreResponse from a dictionary."""
        return cls(metastore_info=_from_dict(d, "metastore_info", MetastoreInfo))


@dataclass
class AccountsUpdateStorageCredentialResponse:
    """The storage credential was successfully updated."""

    credential_info: Optional[StorageCredentialInfo] = None

    def as_dict(self) -> dict:
        """Serializes the AccountsUpdateStorageCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AccountsUpdateStorageCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_info:
            body["credential_info"] = self.credential_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AccountsUpdateStorageCredentialResponse:
        """Deserializes the AccountsUpdateStorageCredentialResponse from a dictionary."""
        return cls(credential_info=_from_dict(d, "credential_info", StorageCredentialInfo))


@dataclass
class ArtifactAllowlistInfo:
    artifact_matchers: Optional[List[ArtifactMatcher]] = None
    """A list of allowed artifact match patterns."""

    created_at: Optional[int] = None
    """Time at which this artifact allowlist was set, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of the user who set the artifact allowlist."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    def as_dict(self) -> dict:
        """Serializes the ArtifactAllowlistInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact_matchers:
            body["artifact_matchers"] = [v.as_dict() for v in self.artifact_matchers]
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ArtifactAllowlistInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact_matchers:
            body["artifact_matchers"] = self.artifact_matchers
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ArtifactAllowlistInfo:
        """Deserializes the ArtifactAllowlistInfo from a dictionary."""
        return cls(
            artifact_matchers=_repeated_dict(d, "artifact_matchers", ArtifactMatcher),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            metastore_id=d.get("metastore_id", None),
        )


@dataclass
class ArtifactMatcher:
    artifact: str
    """The artifact path or maven coordinate"""

    match_type: MatchType
    """The pattern matching type of the artifact"""

    def as_dict(self) -> dict:
        """Serializes the ArtifactMatcher into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.artifact is not None:
            body["artifact"] = self.artifact
        if self.match_type is not None:
            body["match_type"] = self.match_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ArtifactMatcher into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.artifact is not None:
            body["artifact"] = self.artifact
        if self.match_type is not None:
            body["match_type"] = self.match_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ArtifactMatcher:
        """Deserializes the ArtifactMatcher from a dictionary."""
        return cls(artifact=d.get("artifact", None), match_type=_enum(d, "match_type", MatchType))


class ArtifactType(Enum):
    """The artifact type"""

    INIT_SCRIPT = "INIT_SCRIPT"
    LIBRARY_JAR = "LIBRARY_JAR"
    LIBRARY_MAVEN = "LIBRARY_MAVEN"


@dataclass
class AssignResponse:
    def as_dict(self) -> dict:
        """Serializes the AssignResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AssignResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AssignResponse:
        """Deserializes the AssignResponse from a dictionary."""
        return cls()


@dataclass
class AwsCredentials:
    """AWS temporary credentials for API authentication. Read more at
    https://docs.aws.amazon.com/STS/latest/APIReference/API_Credentials.html."""

    access_key_id: Optional[str] = None
    """The access key ID that identifies the temporary credentials."""

    access_point: Optional[str] = None
    """The Amazon Resource Name (ARN) of the S3 access point for temporary credentials related the
    external location."""

    secret_access_key: Optional[str] = None
    """The secret access key that can be used to sign AWS API requests."""

    session_token: Optional[str] = None
    """The token that users must pass to AWS API to use the temporary credentials."""

    def as_dict(self) -> dict:
        """Serializes the AwsCredentials into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        if self.session_token is not None:
            body["session_token"] = self.session_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AwsCredentials into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        if self.session_token is not None:
            body["session_token"] = self.session_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AwsCredentials:
        """Deserializes the AwsCredentials from a dictionary."""
        return cls(
            access_key_id=d.get("access_key_id", None),
            access_point=d.get("access_point", None),
            secret_access_key=d.get("secret_access_key", None),
            session_token=d.get("session_token", None),
        )


@dataclass
class AwsIamRole:
    """The AWS IAM role configuration"""

    external_id: Optional[str] = None
    """The external ID used in role assumption to prevent the confused deputy problem."""

    role_arn: Optional[str] = None
    """The Amazon Resource Name (ARN) of the AWS IAM role used to vend temporary credentials."""

    unity_catalog_iam_arn: Optional[str] = None
    """The Amazon Resource Name (ARN) of the AWS IAM user managed by Databricks. This is the identity
    that is going to assume the AWS IAM role."""

    def as_dict(self) -> dict:
        """Serializes the AwsIamRole into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_id is not None:
            body["external_id"] = self.external_id
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        if self.unity_catalog_iam_arn is not None:
            body["unity_catalog_iam_arn"] = self.unity_catalog_iam_arn
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AwsIamRole into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_id is not None:
            body["external_id"] = self.external_id
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        if self.unity_catalog_iam_arn is not None:
            body["unity_catalog_iam_arn"] = self.unity_catalog_iam_arn
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AwsIamRole:
        """Deserializes the AwsIamRole from a dictionary."""
        return cls(
            external_id=d.get("external_id", None),
            role_arn=d.get("role_arn", None),
            unity_catalog_iam_arn=d.get("unity_catalog_iam_arn", None),
        )


@dataclass
class AwsIamRoleRequest:
    """The AWS IAM role configuration"""

    role_arn: str
    """The Amazon Resource Name (ARN) of the AWS IAM role used to vend temporary credentials."""

    def as_dict(self) -> dict:
        """Serializes the AwsIamRoleRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AwsIamRoleRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AwsIamRoleRequest:
        """Deserializes the AwsIamRoleRequest from a dictionary."""
        return cls(role_arn=d.get("role_arn", None))


@dataclass
class AwsIamRoleResponse:
    """The AWS IAM role configuration"""

    role_arn: str
    """The Amazon Resource Name (ARN) of the AWS IAM role used to vend temporary credentials."""

    external_id: Optional[str] = None
    """The external ID used in role assumption to prevent the confused deputy problem."""

    unity_catalog_iam_arn: Optional[str] = None
    """The Amazon Resource Name (ARN) of the AWS IAM user managed by Databricks. This is the identity
    that is going to assume the AWS IAM role."""

    def as_dict(self) -> dict:
        """Serializes the AwsIamRoleResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_id is not None:
            body["external_id"] = self.external_id
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        if self.unity_catalog_iam_arn is not None:
            body["unity_catalog_iam_arn"] = self.unity_catalog_iam_arn
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AwsIamRoleResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_id is not None:
            body["external_id"] = self.external_id
        if self.role_arn is not None:
            body["role_arn"] = self.role_arn
        if self.unity_catalog_iam_arn is not None:
            body["unity_catalog_iam_arn"] = self.unity_catalog_iam_arn
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AwsIamRoleResponse:
        """Deserializes the AwsIamRoleResponse from a dictionary."""
        return cls(
            external_id=d.get("external_id", None),
            role_arn=d.get("role_arn", None),
            unity_catalog_iam_arn=d.get("unity_catalog_iam_arn", None),
        )


@dataclass
class AwsSqsQueue:
    managed_resource_id: Optional[str] = None
    """Unique identifier included in the name of file events managed cloud resources."""

    queue_url: Optional[str] = None
    """The SQS queue URL in the format ``https://sqs.{region}.amazonaws.com/{account id}/{queue
    name}``. Only required for provided_sqs."""

    def as_dict(self) -> dict:
        """Serializes the AwsSqsQueue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.queue_url is not None:
            body["queue_url"] = self.queue_url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AwsSqsQueue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.queue_url is not None:
            body["queue_url"] = self.queue_url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AwsSqsQueue:
        """Deserializes the AwsSqsQueue from a dictionary."""
        return cls(managed_resource_id=d.get("managed_resource_id", None), queue_url=d.get("queue_url", None))


@dataclass
class AzureActiveDirectoryToken:
    """Azure Active Directory token, essentially the Oauth token for Azure Service Principal or Managed
    Identity. Read more at
    https://learn.microsoft.com/en-us/azure/databricks/dev-tools/api/latest/aad/service-prin-aad-token"""

    aad_token: Optional[str] = None
    """Opaque token that contains claims that you can use in Azure Active Directory to access cloud
    services."""

    def as_dict(self) -> dict:
        """Serializes the AzureActiveDirectoryToken into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aad_token is not None:
            body["aad_token"] = self.aad_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureActiveDirectoryToken into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aad_token is not None:
            body["aad_token"] = self.aad_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureActiveDirectoryToken:
        """Deserializes the AzureActiveDirectoryToken from a dictionary."""
        return cls(aad_token=d.get("aad_token", None))


@dataclass
class AzureEncryptionSettings:
    azure_tenant_id: str

    azure_cmk_access_connector_id: Optional[str] = None

    azure_cmk_managed_identity_id: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the AzureEncryptionSettings into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.azure_cmk_access_connector_id is not None:
            body["azure_cmk_access_connector_id"] = self.azure_cmk_access_connector_id
        if self.azure_cmk_managed_identity_id is not None:
            body["azure_cmk_managed_identity_id"] = self.azure_cmk_managed_identity_id
        if self.azure_tenant_id is not None:
            body["azure_tenant_id"] = self.azure_tenant_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureEncryptionSettings into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.azure_cmk_access_connector_id is not None:
            body["azure_cmk_access_connector_id"] = self.azure_cmk_access_connector_id
        if self.azure_cmk_managed_identity_id is not None:
            body["azure_cmk_managed_identity_id"] = self.azure_cmk_managed_identity_id
        if self.azure_tenant_id is not None:
            body["azure_tenant_id"] = self.azure_tenant_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureEncryptionSettings:
        """Deserializes the AzureEncryptionSettings from a dictionary."""
        return cls(
            azure_cmk_access_connector_id=d.get("azure_cmk_access_connector_id", None),
            azure_cmk_managed_identity_id=d.get("azure_cmk_managed_identity_id", None),
            azure_tenant_id=d.get("azure_tenant_id", None),
        )


@dataclass
class AzureManagedIdentity:
    """The Azure managed identity configuration."""

    access_connector_id: str
    """The Azure resource ID of the Azure Databricks Access Connector. Use the format
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.Databricks/accessConnectors/{connector-name}``."""

    credential_id: Optional[str] = None
    """The Databricks internal ID that represents this managed identity."""

    managed_identity_id: Optional[str] = None
    """The Azure resource ID of the managed identity. Use the format,
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identity-name}``
    This is only available for user-assgined identities. For system-assigned identities, the
    access_connector_id is used to identify the identity. If this field is not provided, then we
    assume the AzureManagedIdentity is using the system-assigned identity."""

    def as_dict(self) -> dict:
        """Serializes the AzureManagedIdentity into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureManagedIdentity into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureManagedIdentity:
        """Deserializes the AzureManagedIdentity from a dictionary."""
        return cls(
            access_connector_id=d.get("access_connector_id", None),
            credential_id=d.get("credential_id", None),
            managed_identity_id=d.get("managed_identity_id", None),
        )


@dataclass
class AzureManagedIdentityRequest:
    """The Azure managed identity configuration."""

    access_connector_id: str
    """The Azure resource ID of the Azure Databricks Access Connector. Use the format
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.Databricks/accessConnectors/{connector-name}``."""

    managed_identity_id: Optional[str] = None
    """The Azure resource ID of the managed identity. Use the format,
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identity-name}``
    This is only available for user-assgined identities. For system-assigned identities, the
    access_connector_id is used to identify the identity. If this field is not provided, then we
    assume the AzureManagedIdentity is using the system-assigned identity."""

    def as_dict(self) -> dict:
        """Serializes the AzureManagedIdentityRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureManagedIdentityRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureManagedIdentityRequest:
        """Deserializes the AzureManagedIdentityRequest from a dictionary."""
        return cls(
            access_connector_id=d.get("access_connector_id", None),
            managed_identity_id=d.get("managed_identity_id", None),
        )


@dataclass
class AzureManagedIdentityResponse:
    """The Azure managed identity configuration."""

    access_connector_id: str
    """The Azure resource ID of the Azure Databricks Access Connector. Use the format
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.Databricks/accessConnectors/{connector-name}``."""

    credential_id: Optional[str] = None
    """The Databricks internal ID that represents this managed identity."""

    managed_identity_id: Optional[str] = None
    """The Azure resource ID of the managed identity. Use the format,
    ``/subscriptions/{guid}/resourceGroups/{rg-name}/providers/Microsoft.ManagedIdentity/userAssignedIdentities/{identity-name}``
    This is only available for user-assgined identities. For system-assigned identities, the
    access_connector_id is used to identify the identity. If this field is not provided, then we
    assume the AzureManagedIdentity is using the system-assigned identity."""

    def as_dict(self) -> dict:
        """Serializes the AzureManagedIdentityResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureManagedIdentityResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_connector_id is not None:
            body["access_connector_id"] = self.access_connector_id
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.managed_identity_id is not None:
            body["managed_identity_id"] = self.managed_identity_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureManagedIdentityResponse:
        """Deserializes the AzureManagedIdentityResponse from a dictionary."""
        return cls(
            access_connector_id=d.get("access_connector_id", None),
            credential_id=d.get("credential_id", None),
            managed_identity_id=d.get("managed_identity_id", None),
        )


@dataclass
class AzureQueueStorage:
    managed_resource_id: Optional[str] = None
    """Unique identifier included in the name of file events managed cloud resources."""

    queue_url: Optional[str] = None
    """The AQS queue URL in the format ``https://{storage account}.queue.core.windows.net/{queue
    name}``. Only required for provided_aqs."""

    resource_group: Optional[str] = None
    """Optional resource group for the queue, event grid subscription, and external location storage
    account. Only required for locations with a service principal storage credential"""

    subscription_id: Optional[str] = None
    """Optional subscription id for the queue, event grid subscription, and external location storage
    account. Required for locations with a service principal storage credential"""

    def as_dict(self) -> dict:
        """Serializes the AzureQueueStorage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.queue_url is not None:
            body["queue_url"] = self.queue_url
        if self.resource_group is not None:
            body["resource_group"] = self.resource_group
        if self.subscription_id is not None:
            body["subscription_id"] = self.subscription_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureQueueStorage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.queue_url is not None:
            body["queue_url"] = self.queue_url
        if self.resource_group is not None:
            body["resource_group"] = self.resource_group
        if self.subscription_id is not None:
            body["subscription_id"] = self.subscription_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureQueueStorage:
        """Deserializes the AzureQueueStorage from a dictionary."""
        return cls(
            managed_resource_id=d.get("managed_resource_id", None),
            queue_url=d.get("queue_url", None),
            resource_group=d.get("resource_group", None),
            subscription_id=d.get("subscription_id", None),
        )


@dataclass
class AzureServicePrincipal:
    """The Azure service principal configuration. Only applicable when purpose is **STORAGE**."""

    directory_id: str
    """The directory ID corresponding to the Azure Active Directory (AAD) tenant of the application."""

    application_id: str
    """The application ID of the application registration within the referenced AAD tenant."""

    client_secret: str
    """The client secret generated for the above app ID in AAD."""

    def as_dict(self) -> dict:
        """Serializes the AzureServicePrincipal into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.application_id is not None:
            body["application_id"] = self.application_id
        if self.client_secret is not None:
            body["client_secret"] = self.client_secret
        if self.directory_id is not None:
            body["directory_id"] = self.directory_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureServicePrincipal into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.application_id is not None:
            body["application_id"] = self.application_id
        if self.client_secret is not None:
            body["client_secret"] = self.client_secret
        if self.directory_id is not None:
            body["directory_id"] = self.directory_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureServicePrincipal:
        """Deserializes the AzureServicePrincipal from a dictionary."""
        return cls(
            application_id=d.get("application_id", None),
            client_secret=d.get("client_secret", None),
            directory_id=d.get("directory_id", None),
        )


@dataclass
class AzureUserDelegationSas:
    """Azure temporary credentials for API authentication. Read more at
    https://docs.microsoft.com/en-us/rest/api/storageservices/create-user-delegation-sas"""

    sas_token: Optional[str] = None
    """The signed URI (SAS Token) used to access blob services for a given path"""

    def as_dict(self) -> dict:
        """Serializes the AzureUserDelegationSas into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.sas_token is not None:
            body["sas_token"] = self.sas_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AzureUserDelegationSas into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.sas_token is not None:
            body["sas_token"] = self.sas_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AzureUserDelegationSas:
        """Deserializes the AzureUserDelegationSas from a dictionary."""
        return cls(sas_token=d.get("sas_token", None))


@dataclass
class BatchCreateAccessRequestsResponse:
    """The access request destinations resolved for each principal and securable in the batch."""

    responses: Optional[List[CreateAccessRequestResponse]] = None
    """The access request destinations for each securable object the principal requested."""

    def as_dict(self) -> dict:
        """Serializes the BatchCreateAccessRequestsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.responses:
            body["responses"] = [v.as_dict() for v in self.responses]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BatchCreateAccessRequestsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.responses:
            body["responses"] = self.responses
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BatchCreateAccessRequestsResponse:
        """Deserializes the BatchCreateAccessRequestsResponse from a dictionary."""
        return cls(responses=_repeated_dict(d, "responses", CreateAccessRequestResponse))


@dataclass
class CancelRefreshResponse:
    def as_dict(self) -> dict:
        """Serializes the CancelRefreshResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CancelRefreshResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CancelRefreshResponse:
        """Deserializes the CancelRefreshResponse from a dictionary."""
        return cls()


@dataclass
class CatalogInfo:
    """A catalog is the first layer of Unity Catalog's three-level namespace and groups the schemas,
    tables, volumes, and other data assets under it. Catalogs created through this API are standard
    catalogs, Delta Sharing catalogs created from a share, or foreign catalogs that mirror a
    database behind a connection to an external data source."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_type: Optional[CatalogType] = None
    """The server sets the catalog type from the create request. Catalogs created through this API are
    MANAGED_CATALOG (standard catalogs), DELTASHARING_CATALOG when created from a share with
    provider_name and share_name, or FOREIGN_CATALOG when created from a connection with
    connection_name. The remaining types are provisioned by Databricks."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    connection_name: Optional[str] = None
    """Naming a connection to an external data source creates a foreign catalog that mirrors a database
    in that source, which requires ownership of or the CREATE FOREIGN CATALOG privilege on the
    connection. Connection-specific settings, such as the database to mirror, go in options. The
    connection cannot be changed after creation."""

    created_at: Optional[int] = None
    """Time at which this catalog was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of catalog creator."""

    custom_max_retention_hours: Optional[int] = None
    """Dropped objects in the catalog remain recoverable for this number of hours before they are
    permanently purged. The value applies to standard catalogs only, must be 0 or within the range
    allowed for the metastore, and is inherited by schemas and tables that do not set their own
    value."""

    effective_predictive_optimization_flag: Optional[EffectivePredictiveOptimizationFlag] = None
    """Indicates the predictive optimization setting that is in effect for the catalog once inherited
    values are resolved."""

    enable_predictive_optimization: Optional[EnablePredictiveOptimization] = None
    """Whether predictive optimization is enabled for this catalog and the objects under it. Valid
    values are ENABLE, DISABLE, and INHERIT, where INHERIT applies the account-level setting.
    Standard catalogs start as INHERIT and other catalog types as DISABLE. It cannot be set when
    creating a catalog; use the update method instead."""

    full_name: Optional[str] = None
    """The full name of the catalog. Corresponds with the name field."""

    isolation_mode: Optional[CatalogIsolationMode] = None
    """Whether the catalog is accessible from all workspaces attached to the metastore (OPEN) or only
    from the workspaces bound to it (ISOLATED). It cannot be set when creating a catalog; change it
    with the update method and manage the bound workspaces with the workspace bindings API. See
    `Workspace-catalog binding <https://docs.databricks.com/aws/en/catalogs/binding>`__."""

    managed_encryption_settings: Optional[EncryptionSettings] = None
    """Customer-managed key (CMK) settings control the encryption at rest of the catalog's managed
    data."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    name: Optional[str] = None
    """The name of the catalog is stored in lowercase, can be at most 255 characters long, and cannot
    contain periods, spaces, forward slashes, or control characters."""

    options: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    owner: Optional[str] = None
    """Username of current owner of catalog."""

    properties: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    provider_name: Optional[str] = None
    """The Delta Sharing provider that owns the share must be named here, together with share_name, to
    create a Delta Sharing catalog that exposes the data of the share on a remote sharing server.
    The provider cannot be changed after creation."""

    provisioning_info: Optional[ProvisioningInfo] = None
    """Indicates the provisioning status of the catalog. It is present only for catalogs that are
    provisioned asynchronously."""

    securable_type: Optional[SecurableType] = None
    """The securable type is always CATALOG for a catalog."""

    share_name: Optional[str] = None
    """The share under the Delta Sharing provider must be named here, together with provider_name, to
    create a Delta Sharing catalog. The share cannot be changed after creation."""

    storage_location: Optional[str] = None
    """The server derives this full storage location URL for managed tables and volumes within the
    catalog from storage_root and the catalog ID."""

    storage_root: Optional[str] = None
    """Managed tables and volumes in the catalog are stored under this storage root URL. The path must
    be inside an external location on which the caller has the CREATE MANAGED STORAGE privilege. If
    omitted, managed data is stored under the metastore's root storage location, which must then be
    configured. Delta Sharing catalogs cannot have a storage root."""

    updated_at: Optional[int] = None
    """Time at which this catalog was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified catalog."""

    def as_dict(self) -> dict:
        """Serializes the CatalogInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_type is not None:
            body["catalog_type"] = self.catalog_type.value
        if self.comment is not None:
            body["comment"] = self.comment
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = self.custom_max_retention_hours
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag.as_dict()
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization.value
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode.value
        if self.managed_encryption_settings:
            body["managed_encryption_settings"] = self.managed_encryption_settings.as_dict()
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.provider_name is not None:
            body["provider_name"] = self.provider_name
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info.as_dict()
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type.value
        if self.share_name is not None:
            body["share_name"] = self.share_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CatalogInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_type is not None:
            body["catalog_type"] = self.catalog_type
        if self.comment is not None:
            body["comment"] = self.comment
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = self.custom_max_retention_hours
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode
        if self.managed_encryption_settings:
            body["managed_encryption_settings"] = self.managed_encryption_settings
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.provider_name is not None:
            body["provider_name"] = self.provider_name
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.share_name is not None:
            body["share_name"] = self.share_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CatalogInfo:
        """Deserializes the CatalogInfo from a dictionary."""
        return cls(
            browse_only=d.get("browse_only", None),
            catalog_type=_enum(d, "catalog_type", CatalogType),
            comment=d.get("comment", None),
            connection_name=d.get("connection_name", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            custom_max_retention_hours=_int64(d, "custom_max_retention_hours"),
            effective_predictive_optimization_flag=_from_dict(
                d, "effective_predictive_optimization_flag", EffectivePredictiveOptimizationFlag
            ),
            enable_predictive_optimization=_enum(d, "enable_predictive_optimization", EnablePredictiveOptimization),
            full_name=d.get("full_name", None),
            isolation_mode=_enum(d, "isolation_mode", CatalogIsolationMode),
            managed_encryption_settings=_from_dict(d, "managed_encryption_settings", EncryptionSettings),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            options=d.get("options", None),
            owner=d.get("owner", None),
            properties=d.get("properties", None),
            provider_name=d.get("provider_name", None),
            provisioning_info=_from_dict(d, "provisioning_info", ProvisioningInfo),
            securable_type=_enum(d, "securable_type", SecurableType),
            share_name=d.get("share_name", None),
            storage_location=d.get("storage_location", None),
            storage_root=d.get("storage_root", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


class CatalogIsolationMode(Enum):
    ISOLATED = "ISOLATED"
    OPEN = "OPEN"


class CatalogType(Enum):
    """The type of the catalog."""

    DELTASHARING_CATALOG = "DELTASHARING_CATALOG"
    FOREIGN_CATALOG = "FOREIGN_CATALOG"
    INTERNAL_CATALOG = "INTERNAL_CATALOG"
    MANAGED_CATALOG = "MANAGED_CATALOG"
    MANAGED_ONLINE_CATALOG = "MANAGED_ONLINE_CATALOG"
    SYSTEM_CATALOG = "SYSTEM_CATALOG"


@dataclass
class CloudflareApiToken:
    """The Cloudflare API token configuration. Read more at
    https://developers.cloudflare.com/r2/api/s3/tokens/"""

    access_key_id: str
    """The access key ID associated with the API token."""

    secret_access_key: str
    """The secret access token generated for the above access key ID."""

    account_id: Optional[str] = None
    """The ID of the account associated with the API token."""

    def as_dict(self) -> dict:
        """Serializes the CloudflareApiToken into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.account_id is not None:
            body["account_id"] = self.account_id
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CloudflareApiToken into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.account_id is not None:
            body["account_id"] = self.account_id
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CloudflareApiToken:
        """Deserializes the CloudflareApiToken from a dictionary."""
        return cls(
            access_key_id=d.get("access_key_id", None),
            account_id=d.get("account_id", None),
            secret_access_key=d.get("secret_access_key", None),
        )


@dataclass
class ColumnInfo:
    comment: Optional[str] = None
    """User-provided free-form text description."""

    mask: Optional[ColumnMask] = None
    """The column mask function applied to this column, if any. A column mask is a SQL user-defined
    function that transforms the values a query returns for the column. See
    https://docs.databricks.com/aws/en/tables/row-and-column-filters for details."""

    name: Optional[str] = None
    """Name of Column."""

    nullable: Optional[bool] = None
    """Whether field may be Null (default: true)."""

    partition_index: Optional[int] = None
    """Partition index for column."""

    position: Optional[int] = None
    """Ordinal position of column (starting at position 0)."""

    type_interval_type: Optional[str] = None
    """Format of IntervalType."""

    type_json: Optional[str] = None
    """Full data type specification, JSON-serialized."""

    type_name: Optional[ColumnTypeName] = None
    """The name of the column's data type, for example STRING, DECIMAL or STRUCT. The complete type,
    including parameters such as the precision of a decimal or the element type of an array, is in
    type_text."""

    type_precision: Optional[int] = None
    """Digits of precision; required for DecimalTypes."""

    type_scale: Optional[int] = None
    """Digits to right of decimal; Required for DecimalTypes."""

    type_text: Optional[str] = None
    """Full data type specification as SQL/catalogString text."""

    def as_dict(self) -> dict:
        """Serializes the ColumnInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.mask:
            body["mask"] = self.mask.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.nullable is not None:
            body["nullable"] = self.nullable
        if self.partition_index is not None:
            body["partition_index"] = self.partition_index
        if self.position is not None:
            body["position"] = self.position
        if self.type_interval_type is not None:
            body["type_interval_type"] = self.type_interval_type
        if self.type_json is not None:
            body["type_json"] = self.type_json
        if self.type_name is not None:
            body["type_name"] = self.type_name.value
        if self.type_precision is not None:
            body["type_precision"] = self.type_precision
        if self.type_scale is not None:
            body["type_scale"] = self.type_scale
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.mask:
            body["mask"] = self.mask
        if self.name is not None:
            body["name"] = self.name
        if self.nullable is not None:
            body["nullable"] = self.nullable
        if self.partition_index is not None:
            body["partition_index"] = self.partition_index
        if self.position is not None:
            body["position"] = self.position
        if self.type_interval_type is not None:
            body["type_interval_type"] = self.type_interval_type
        if self.type_json is not None:
            body["type_json"] = self.type_json
        if self.type_name is not None:
            body["type_name"] = self.type_name
        if self.type_precision is not None:
            body["type_precision"] = self.type_precision
        if self.type_scale is not None:
            body["type_scale"] = self.type_scale
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnInfo:
        """Deserializes the ColumnInfo from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            mask=_from_dict(d, "mask", ColumnMask),
            name=d.get("name", None),
            nullable=d.get("nullable", None),
            partition_index=d.get("partition_index", None),
            position=d.get("position", None),
            type_interval_type=d.get("type_interval_type", None),
            type_json=d.get("type_json", None),
            type_name=_enum(d, "type_name", ColumnTypeName),
            type_precision=d.get("type_precision", None),
            type_scale=d.get("type_scale", None),
            type_text=d.get("type_text", None),
        )


@dataclass
class ColumnMask:
    function_name: Optional[str] = None
    """The full name of the column mask SQL UDF."""

    using_arguments: Optional[List[PolicyFunctionArgument]] = None
    """The list of table columns or literals to be passed as additional arguments to a column mask
    function, carrying the type (column reference vs constant literal) of each argument. Deprecated:
    use using_column_names instead."""

    using_column_names: Optional[List[str]] = None
    """The list of additional table columns to be passed as input to the column mask function. The
    first arg of the mask function should be of the type of the column being masked and the types of
    the rest of the args should match the types of columns in 'using_column_names'."""

    def as_dict(self) -> dict:
        """Serializes the ColumnMask into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.using_arguments:
            body["using_arguments"] = [v.as_dict() for v in self.using_arguments]
        if self.using_column_names:
            body["using_column_names"] = [v for v in self.using_column_names]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnMask into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.using_arguments:
            body["using_arguments"] = self.using_arguments
        if self.using_column_names:
            body["using_column_names"] = self.using_column_names
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnMask:
        """Deserializes the ColumnMask from a dictionary."""
        return cls(
            function_name=d.get("function_name", None),
            using_arguments=_repeated_dict(d, "using_arguments", PolicyFunctionArgument),
            using_column_names=d.get("using_column_names", None),
        )


@dataclass
class ColumnMaskOptions:
    function_name: str
    """The fully qualified name of the column mask function. The function is called on each row of the
    target table. The function's first argument and its return type should match the type of the
    masked column. Required on create and update."""

    on_column: str
    """The alias of the column to be masked. The alias must refer to one of matched columns. The values
    of the column is passed to the column mask function as the first argument. Required on create
    and update."""

    using: Optional[List[FunctionArgument]] = None
    """Optional list of column aliases or constant literals to be passed as additional arguments to the
    column mask function. The type of each column should match the positional argument of the column
    mask function."""

    def as_dict(self) -> dict:
        """Serializes the ColumnMaskOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.on_column is not None:
            body["on_column"] = self.on_column
        if self.using:
            body["using"] = [v.as_dict() for v in self.using]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnMaskOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.on_column is not None:
            body["on_column"] = self.on_column
        if self.using:
            body["using"] = self.using
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnMaskOptions:
        """Deserializes the ColumnMaskOptions from a dictionary."""
        return cls(
            function_name=d.get("function_name", None),
            on_column=d.get("on_column", None),
            using=_repeated_dict(d, "using", FunctionArgument),
        )


@dataclass
class ColumnRelationship:
    """Mapping from a column of the source object to a column of the target object."""

    source: Optional[str] = None
    """Name of the column in the source object."""

    target: Optional[str] = None
    """Name of the column in the target object."""

    def as_dict(self) -> dict:
        """Serializes the ColumnRelationship into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.source is not None:
            body["source"] = self.source
        if self.target is not None:
            body["target"] = self.target
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnRelationship into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.source is not None:
            body["source"] = self.source
        if self.target is not None:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnRelationship:
        """Deserializes the ColumnRelationship from a dictionary."""
        return cls(source=d.get("source", None), target=d.get("target", None))


@dataclass
class ColumnTagValueExtraction:
    """Extracts the value of a column-level tag: get_column_tag_value(col, "tagKey")."""

    column_alias: str
    """The alias from MATCH COLUMNS that identifies the column."""

    tag_key: str
    """1024 matches the max_length on FunctionArgument.constant above."""

    def as_dict(self) -> dict:
        """Serializes the ColumnTagValueExtraction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column_alias is not None:
            body["column_alias"] = self.column_alias
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ColumnTagValueExtraction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column_alias is not None:
            body["column_alias"] = self.column_alias
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ColumnTagValueExtraction:
        """Deserializes the ColumnTagValueExtraction from a dictionary."""
        return cls(column_alias=d.get("column_alias", None), tag_key=d.get("tag_key", None))


class ColumnTypeName(Enum):
    ARRAY = "ARRAY"
    BINARY = "BINARY"
    BOOLEAN = "BOOLEAN"
    BYTE = "BYTE"
    CHAR = "CHAR"
    DATE = "DATE"
    DECIMAL = "DECIMAL"
    DOUBLE = "DOUBLE"
    FLOAT = "FLOAT"
    GEOGRAPHY = "GEOGRAPHY"
    GEOMETRY = "GEOMETRY"
    INT = "INT"
    INTERVAL = "INTERVAL"
    LONG = "LONG"
    MAP = "MAP"
    NULL = "NULL"
    SHORT = "SHORT"
    STRING = "STRING"
    STRUCT = "STRUCT"
    TABLE_TYPE = "TABLE_TYPE"
    TIMESTAMP = "TIMESTAMP"
    TIMESTAMP_NTZ = "TIMESTAMP_NTZ"
    USER_DEFINED_TYPE = "USER_DEFINED_TYPE"
    VARIANT = "VARIANT"


@dataclass
class ConnectionDependency:
    """A connection that is dependent on a SQL object."""

    connection_name: Optional[str] = None
    """Full name of the dependent connection, in the form of **connection_name**."""

    def as_dict(self) -> dict:
        """Serializes the ConnectionDependency into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConnectionDependency into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connection_name is not None:
            body["connection_name"] = self.connection_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConnectionDependency:
        """Deserializes the ConnectionDependency from a dictionary."""
        return cls(connection_name=d.get("connection_name", None))


@dataclass
class ConnectionInfo:
    comment: Optional[str] = None
    """User-provided free-form text description."""

    connection_id: Optional[str] = None
    """Unique identifier of the Connection."""

    connection_type: Optional[ConnectionType] = None
    """The type of external data source or service that the connection reaches. The connection type
    determines which keys are required in options and cannot be changed after creation."""

    created_at: Optional[int] = None
    """Time at which this connection was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of connection creator."""

    credential_type: Optional[CredentialType] = None
    """The type of credential that is used to authenticate to the external data source. The server
    derives it from the connection type and the keys present in options."""

    environment_settings: Optional[EnvironmentSettings] = None
    """Environment settings for the connection, such as the Java libraries that it needs and the
    environment version."""

    full_name: Optional[str] = None
    """Full name of connection."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    name: Optional[str] = None
    """Name of the connection."""

    options: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    owner: Optional[str] = None
    """Username of the current owner of the connection. The creator becomes the owner at creation, and
    ownership can be transferred on update."""

    properties: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    provisioning_info: Optional[ProvisioningInfo] = None
    """Provisioning status of the connection."""

    read_only: Optional[bool] = None
    """Whether the connection is read only. All connections are currently read only, so a value set on
    create or update is ignored."""

    secrets: Optional[Dict[str, str]] = None
    """A map of option names to UC Secret references. Keys are connection option names (same as in
    OptionsKVPairs) and values are UC Secret fully qualified names."""

    securable_type: Optional[SecurableType] = None
    """The type of Unity Catalog securable. This is always CONNECTION."""

    updated_at: Optional[int] = None
    """Time at which this connection was updated, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified connection."""

    url: Optional[str] = None
    """URL of the remote data source. The server derives it from the host, port and path options."""

    def as_dict(self) -> dict:
        """Serializes the ConnectionInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.connection_id is not None:
            body["connection_id"] = self.connection_id
        if self.connection_type is not None:
            body["connection_type"] = self.connection_type.value
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.credential_type is not None:
            body["credential_type"] = self.credential_type.value
        if self.environment_settings:
            body["environment_settings"] = self.environment_settings.as_dict()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info.as_dict()
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.secrets:
            body["secrets"] = self.secrets
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type.value
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ConnectionInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.connection_id is not None:
            body["connection_id"] = self.connection_id
        if self.connection_type is not None:
            body["connection_type"] = self.connection_type
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.credential_type is not None:
            body["credential_type"] = self.credential_type
        if self.environment_settings:
            body["environment_settings"] = self.environment_settings
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.secrets:
            body["secrets"] = self.secrets
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ConnectionInfo:
        """Deserializes the ConnectionInfo from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            connection_id=d.get("connection_id", None),
            connection_type=_enum(d, "connection_type", ConnectionType),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            credential_type=_enum(d, "credential_type", CredentialType),
            environment_settings=_from_dict(d, "environment_settings", EnvironmentSettings),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            options=d.get("options", None),
            owner=d.get("owner", None),
            properties=d.get("properties", None),
            provisioning_info=_from_dict(d, "provisioning_info", ProvisioningInfo),
            read_only=d.get("read_only", None),
            secrets=d.get("secrets", None),
            securable_type=_enum(d, "securable_type", SecurableType),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            url=d.get("url", None),
        )


class ConnectionType(Enum):
    AWS_SECRETS_MANAGER = "AWS_SECRETS_MANAGER"
    AZURE_KEY_VAULT = "AZURE_KEY_VAULT"
    BIGQUERY = "BIGQUERY"
    CONFLUENCE = "CONFLUENCE"
    DATABRICKS = "DATABRICKS"
    DYNAMICS365 = "DYNAMICS365"
    GA4_RAW_DATA = "GA4_RAW_DATA"
    GITHUB = "GITHUB"
    GLUE = "GLUE"
    GOOGLE_ADS = "GOOGLE_ADS"
    HIVE_METASTORE = "HIVE_METASTORE"
    HTTP = "HTTP"
    HUBSPOT = "HUBSPOT"
    JDBC = "JDBC"
    META_MARKETING = "META_MARKETING"
    MYSQL = "MYSQL"
    NETSUITE = "NETSUITE"
    ORACLE = "ORACLE"
    OUTLOOK = "OUTLOOK"
    POSTGRESQL = "POSTGRESQL"
    POWER_BI = "POWER_BI"
    REDSHIFT = "REDSHIFT"
    SALESFORCE = "SALESFORCE"
    SALESFORCE_DATA_CLOUD = "SALESFORCE_DATA_CLOUD"
    SERVICENOW = "SERVICENOW"
    SMARTSHEET = "SMARTSHEET"
    SNOWFLAKE = "SNOWFLAKE"
    SQLDW = "SQLDW"
    SQLSERVER = "SQLSERVER"
    TERADATA = "TERADATA"
    TIKTOK_ADS = "TIKTOK_ADS"
    UNKNOWN_CONNECTION_TYPE = "UNKNOWN_CONNECTION_TYPE"
    WORKDAY_RAAS = "WORKDAY_RAAS"
    ZENDESK = "ZENDESK"


@dataclass
class ContinuousUpdateStatus:
    """Detailed status of an online table. Shown if the online table is in the ONLINE_CONTINUOUS_UPDATE
    or the ONLINE_UPDATING_PIPELINE_RESOURCES state."""

    initial_pipeline_sync_progress: Optional[PipelineProgress] = None
    """Progress of the initial data synchronization."""

    last_processed_commit_version: Optional[int] = None
    """The last source table Delta version that was synced to the online table. Note that this Delta
    version may not be completely synced to the online table yet."""

    timestamp: Optional[str] = None
    """The timestamp of the last time any data was synchronized from the source table to the online
    table."""

    def as_dict(self) -> dict:
        """Serializes the ContinuousUpdateStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.initial_pipeline_sync_progress:
            body["initial_pipeline_sync_progress"] = self.initial_pipeline_sync_progress.as_dict()
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ContinuousUpdateStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.initial_pipeline_sync_progress:
            body["initial_pipeline_sync_progress"] = self.initial_pipeline_sync_progress
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ContinuousUpdateStatus:
        """Deserializes the ContinuousUpdateStatus from a dictionary."""
        return cls(
            initial_pipeline_sync_progress=_from_dict(d, "initial_pipeline_sync_progress", PipelineProgress),
            last_processed_commit_version=_int64(d, "last_processed_commit_version"),
            timestamp=d.get("timestamp", None),
        )


@dataclass
class CreateAccessRequest:
    behalf_of: Optional[Principal] = None
    """Optional. The principal this request is for. Empty ``behalf_of`` defaults to the requester's
    identity.
    
    Principals must be unique across the API call."""

    comment: Optional[str] = None
    """Optional. Comment associated with the request.
    
    At most 200 characters, can only contain lowercase/uppercase letters (a-z, A-Z), numbers (0-9),
    punctuation, and spaces."""

    securable_permissions: Optional[List[SecurablePermissions]] = None
    """List of securables and their corresponding requested UC privileges.
    
    At most 30 securables can be requested for a principal per batched call. Each securable can only
    be requested once per principal."""

    def as_dict(self) -> dict:
        """Serializes the CreateAccessRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.behalf_of:
            body["behalf_of"] = self.behalf_of.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.securable_permissions:
            body["securable_permissions"] = [v.as_dict() for v in self.securable_permissions]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateAccessRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.behalf_of:
            body["behalf_of"] = self.behalf_of
        if self.comment is not None:
            body["comment"] = self.comment
        if self.securable_permissions:
            body["securable_permissions"] = self.securable_permissions
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateAccessRequest:
        """Deserializes the CreateAccessRequest from a dictionary."""
        return cls(
            behalf_of=_from_dict(d, "behalf_of", Principal),
            comment=d.get("comment", None),
            securable_permissions=_repeated_dict(d, "securable_permissions", SecurablePermissions),
        )


@dataclass
class CreateAccessRequestResponse:
    behalf_of: Optional[Principal] = None
    """The principal the request was made on behalf of."""

    request_destinations: Optional[List[AccessRequestDestinations]] = None
    """The access request destinations for all the securables the principal requested."""

    def as_dict(self) -> dict:
        """Serializes the CreateAccessRequestResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.behalf_of:
            body["behalf_of"] = self.behalf_of.as_dict()
        if self.request_destinations:
            body["request_destinations"] = [v.as_dict() for v in self.request_destinations]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateAccessRequestResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.behalf_of:
            body["behalf_of"] = self.behalf_of
        if self.request_destinations:
            body["request_destinations"] = self.request_destinations
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateAccessRequestResponse:
        """Deserializes the CreateAccessRequestResponse from a dictionary."""
        return cls(
            behalf_of=_from_dict(d, "behalf_of", Principal),
            request_destinations=_repeated_dict(d, "request_destinations", AccessRequestDestinations),
        )


@dataclass
class CreateAccountsMetastore:
    name: str
    """The user-specified name of the metastore."""

    external_access_enabled: Optional[bool] = None
    """Whether to allow non-DBR clients to directly access entities under the metastore."""

    region: Optional[str] = None
    """Cloud region which the metastore serves (e.g., ``us-west-2``, ``westus``)."""

    storage_root: Optional[str] = None
    """The storage root URL for metastore"""

    def as_dict(self) -> dict:
        """Serializes the CreateAccountsMetastore into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.name is not None:
            body["name"] = self.name
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateAccountsMetastore into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.name is not None:
            body["name"] = self.name
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateAccountsMetastore:
        """Deserializes the CreateAccountsMetastore from a dictionary."""
        return cls(
            external_access_enabled=d.get("external_access_enabled", None),
            name=d.get("name", None),
            region=d.get("region", None),
            storage_root=d.get("storage_root", None),
        )


@dataclass
class CreateAccountsStorageCredential:
    """A storage credential represents an authentication and authorization mechanism for accessing data
    stored on your cloud tenant. It holds exactly one cloud credential, for example an AWS IAM role,
    an Azure managed identity or service principal, or a GCP service account. Only the field for the
    selected credential type is set in requests and responses."""

    name: str
    """The credential name. The name must be unique among storage and service credentials within the
    metastore."""

    aws_iam_role: Optional[AwsIamRoleRequest] = None
    """The AWS IAM role configuration."""

    azure_managed_identity: Optional[AzureManagedIdentityRequest] = None
    """The Azure managed identity configuration."""

    azure_service_principal: Optional[AzureServicePrincipal] = None
    """The Azure service principal configuration."""

    cloudflare_api_token: Optional[CloudflareApiToken] = None
    """The Cloudflare API token configuration."""

    comment: Optional[str] = None
    """Comment associated with the credential."""

    databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountRequest] = None
    """The Databricks managed GCP service account configuration."""

    read_only: Optional[bool] = None
    """Whether the credential is usable only for read operations. Only applicable when purpose is
    **STORAGE**."""

    def as_dict(self) -> dict:
        """Serializes the CreateAccountsStorageCredential into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role.as_dict()
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity.as_dict()
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal.as_dict()
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account.as_dict()
        if self.name is not None:
            body["name"] = self.name
        if self.read_only is not None:
            body["read_only"] = self.read_only
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateAccountsStorageCredential into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token
        if self.comment is not None:
            body["comment"] = self.comment
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account
        if self.name is not None:
            body["name"] = self.name
        if self.read_only is not None:
            body["read_only"] = self.read_only
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateAccountsStorageCredential:
        """Deserializes the CreateAccountsStorageCredential from a dictionary."""
        return cls(
            aws_iam_role=_from_dict(d, "aws_iam_role", AwsIamRoleRequest),
            azure_managed_identity=_from_dict(d, "azure_managed_identity", AzureManagedIdentityRequest),
            azure_service_principal=_from_dict(d, "azure_service_principal", AzureServicePrincipal),
            cloudflare_api_token=_from_dict(d, "cloudflare_api_token", CloudflareApiToken),
            comment=d.get("comment", None),
            databricks_gcp_service_account=_from_dict(
                d, "databricks_gcp_service_account", DatabricksGcpServiceAccountRequest
            ),
            name=d.get("name", None),
            read_only=d.get("read_only", None),
        )


@dataclass
class CreateFunction:
    """A user-defined function (UDF) registered in Unity Catalog. A function belongs to a schema and is
    referenced as catalog_name.schema_name.function_name. Its body is either a SQL expression or
    query, or source code in an external language such as Python. See
    https://docs.databricks.com/aws/en/udf/unity-catalog for an overview."""

    name: str
    """Name of function, relative to parent schema."""

    catalog_name: str
    """Name of parent Catalog."""

    schema_name: str
    """Name of parent Schema relative to its parent Catalog."""

    input_params: FunctionParameterInfos
    """Input parameters of the function. When it is set, parameters must contain at least one entry. A
    function that takes no arguments omits input_params, even though the Create request schema marks
    it as required."""

    data_type: ColumnTypeName
    """Data type of the value the function returns. A table function uses TABLE_TYPE and describes its
    result columns in return_params, except for a polymorphic Python UDTF, which omits them."""

    full_data_type: str
    """Return data type of the function in SQL syntax, including any type parameters such as precision
    and scale."""

    routine_body: CreateFunctionRoutineBody
    """Language of the function body. SQL means that routine_definition holds a SQL expression or
    query. EXTERNAL means that it holds source code in the language named by external_language, and
    sql_data_access must then be NO_SQL."""

    routine_definition: str
    """Body of the function. For a SQL function it is the expression or query that computes the result;
    for an EXTERNAL function it is the source code of the function. It is omitted when the caller
    can only browse the function."""

    parameter_style: CreateFunctionParameterStyle
    """How arguments are passed to the function body. S means that each argument is passed as a single
    scalar value."""

    is_deterministic: bool
    """Whether the function returns the same result for the same arguments. It corresponds to the
    DETERMINISTIC characteristic of CREATE FUNCTION."""

    sql_data_access: CreateFunctionSqlDataAccess
    """How the function body interacts with SQL data. CONTAINS_SQL means that the body contains SQL but
    reads no table or view, READS_SQL_DATA means that it reads a table or view, and NO_SQL is
    required for EXTERNAL functions."""

    is_null_call: bool
    """Whether the function is a null-call function in the sense of the SQL standard, which returns
    NULL whenever any argument is NULL."""

    security_type: CreateFunctionSecurityType
    """Whose privileges the function body runs with. DEFINER runs it with the privileges of the
    function owner."""

    specific_name: str
    """Specific name of the function. Set it to the same value as name."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    external_language: Optional[str] = None
    """Language of the function body for an EXTERNAL function. It is required when routine_body is
    EXTERNAL."""

    external_name: Optional[str] = None
    """Name of the function in its external language. It is reserved for future use."""

    properties: Optional[str] = None
    """JSON-serialized key-value pair map, encoded (escaped) as a string."""

    return_params: Optional[FunctionParameterInfos] = None
    """Result columns of a table function. Set it when data_type is TABLE_TYPE, except for a
    polymorphic Python UDTF (an EXTERNAL Python function with full_data_type "()"), which must not
    set it."""

    routine_dependencies: Optional[DependencyList] = None
    """Function dependencies. For external UDFs, dependencies may contain only credential, secret, or
    volume objects."""

    sql_path: Optional[str] = None
    """List of schemas whose objects can be referenced without qualification."""

    def as_dict(self) -> dict:
        """Serializes the CreateFunction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.data_type is not None:
            body["data_type"] = self.data_type.value
        if self.external_language is not None:
            body["external_language"] = self.external_language
        if self.external_name is not None:
            body["external_name"] = self.external_name
        if self.full_data_type is not None:
            body["full_data_type"] = self.full_data_type
        if self.input_params:
            body["input_params"] = self.input_params.as_dict()
        if self.is_deterministic is not None:
            body["is_deterministic"] = self.is_deterministic
        if self.is_null_call is not None:
            body["is_null_call"] = self.is_null_call
        if self.name is not None:
            body["name"] = self.name
        if self.parameter_style is not None:
            body["parameter_style"] = self.parameter_style.value
        if self.properties is not None:
            body["properties"] = self.properties
        if self.return_params:
            body["return_params"] = self.return_params.as_dict()
        if self.routine_body is not None:
            body["routine_body"] = self.routine_body.value
        if self.routine_definition is not None:
            body["routine_definition"] = self.routine_definition
        if self.routine_dependencies:
            body["routine_dependencies"] = self.routine_dependencies.as_dict()
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.security_type is not None:
            body["security_type"] = self.security_type.value
        if self.specific_name is not None:
            body["specific_name"] = self.specific_name
        if self.sql_data_access is not None:
            body["sql_data_access"] = self.sql_data_access.value
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateFunction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.data_type is not None:
            body["data_type"] = self.data_type
        if self.external_language is not None:
            body["external_language"] = self.external_language
        if self.external_name is not None:
            body["external_name"] = self.external_name
        if self.full_data_type is not None:
            body["full_data_type"] = self.full_data_type
        if self.input_params:
            body["input_params"] = self.input_params
        if self.is_deterministic is not None:
            body["is_deterministic"] = self.is_deterministic
        if self.is_null_call is not None:
            body["is_null_call"] = self.is_null_call
        if self.name is not None:
            body["name"] = self.name
        if self.parameter_style is not None:
            body["parameter_style"] = self.parameter_style
        if self.properties is not None:
            body["properties"] = self.properties
        if self.return_params:
            body["return_params"] = self.return_params
        if self.routine_body is not None:
            body["routine_body"] = self.routine_body
        if self.routine_definition is not None:
            body["routine_definition"] = self.routine_definition
        if self.routine_dependencies:
            body["routine_dependencies"] = self.routine_dependencies
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.security_type is not None:
            body["security_type"] = self.security_type
        if self.specific_name is not None:
            body["specific_name"] = self.specific_name
        if self.sql_data_access is not None:
            body["sql_data_access"] = self.sql_data_access
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateFunction:
        """Deserializes the CreateFunction from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            data_type=_enum(d, "data_type", ColumnTypeName),
            external_language=d.get("external_language", None),
            external_name=d.get("external_name", None),
            full_data_type=d.get("full_data_type", None),
            input_params=_from_dict(d, "input_params", FunctionParameterInfos),
            is_deterministic=d.get("is_deterministic", None),
            is_null_call=d.get("is_null_call", None),
            name=d.get("name", None),
            parameter_style=_enum(d, "parameter_style", CreateFunctionParameterStyle),
            properties=d.get("properties", None),
            return_params=_from_dict(d, "return_params", FunctionParameterInfos),
            routine_body=_enum(d, "routine_body", CreateFunctionRoutineBody),
            routine_definition=d.get("routine_definition", None),
            routine_dependencies=_from_dict(d, "routine_dependencies", DependencyList),
            schema_name=d.get("schema_name", None),
            security_type=_enum(d, "security_type", CreateFunctionSecurityType),
            specific_name=d.get("specific_name", None),
            sql_data_access=_enum(d, "sql_data_access", CreateFunctionSqlDataAccess),
            sql_path=d.get("sql_path", None),
        )


class CreateFunctionParameterStyle(Enum):
    S = "S"


class CreateFunctionRoutineBody(Enum):
    EXTERNAL = "EXTERNAL"
    SQL = "SQL"


class CreateFunctionSecurityType(Enum):
    DEFINER = "DEFINER"


class CreateFunctionSqlDataAccess(Enum):
    CONTAINS_SQL = "CONTAINS_SQL"
    NO_SQL = "NO_SQL"
    READS_SQL_DATA = "READS_SQL_DATA"


@dataclass
class CreateMetastoreAssignment:
    workspace_id: int
    """A workspace ID."""

    metastore_id: str
    """The unique ID of the metastore."""

    default_catalog_name: str
    """The name of the default catalog in the metastore. This field is deprecated. Please use "Default
    Namespace API" to configure the default catalog for a Databricks workspace."""

    def as_dict(self) -> dict:
        """Serializes the CreateMetastoreAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateMetastoreAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateMetastoreAssignment:
        """Deserializes the CreateMetastoreAssignment from a dictionary."""
        return cls(
            default_catalog_name=d.get("default_catalog_name", None),
            metastore_id=d.get("metastore_id", None),
            workspace_id=_int64(d, "workspace_id"),
        )


@dataclass
class CreateRequestExternalLineage:
    """A lineage relationship between a source object and a target object, where at least one of the
    two is an external metadata object. The other object can be a Unity Catalog table, a cloud
    storage path, a model version, or another external metadata object. A relationship is identified
    by its source and target; optional column mappings and key-value properties describe the data
    flow between them."""

    source: ExternalLineageObject
    """Source object of the external lineage relationship."""

    target: ExternalLineageObject
    """Target object of the external lineage relationship."""

    columns: Optional[List[ColumnRelationship]] = None
    """List of column relationships between source and target objects. The combined size of all source
    and target column names is limited."""

    id: Optional[str] = None
    """Unique identifier of the external lineage relationship."""

    properties: Optional[Dict[str, str]] = None
    """Key-value properties associated with the external lineage relationship. The combined length of
    all keys and values must not exceed 5000 characters."""

    def as_dict(self) -> dict:
        """Serializes the CreateRequestExternalLineage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source.as_dict()
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CreateRequestExternalLineage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns:
            body["columns"] = self.columns
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CreateRequestExternalLineage:
        """Deserializes the CreateRequestExternalLineage from a dictionary."""
        return cls(
            columns=_repeated_dict(d, "columns", ColumnRelationship),
            id=d.get("id", None),
            properties=d.get("properties", None),
            source=_from_dict(d, "source", ExternalLineageObject),
            target=_from_dict(d, "target", ExternalLineageObject),
        )


@dataclass
class CredentialDependency:
    """A credential that is dependent on a SQL object."""

    credential_name: Optional[str] = None
    """Full name of the dependent credential, in the form of **credential_name**."""

    def as_dict(self) -> dict:
        """Serializes the CredentialDependency into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_name is not None:
            body["credential_name"] = self.credential_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CredentialDependency into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_name is not None:
            body["credential_name"] = self.credential_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CredentialDependency:
        """Deserializes the CredentialDependency from a dictionary."""
        return cls(credential_name=d.get("credential_name", None))


@dataclass
class CredentialInfo:
    """A storage credential represents an authentication and authorization mechanism for accessing data
    stored on your cloud tenant. It holds exactly one cloud credential, for example an AWS IAM role,
    an Azure managed identity or service principal, or a GCP service account. Only the field for the
    selected credential type is set in requests and responses."""

    aws_iam_role: Optional[AwsIamRole] = None
    """The AWS IAM role configuration."""

    azure_managed_identity: Optional[AzureManagedIdentity] = None
    """The Azure managed identity configuration."""

    azure_service_principal: Optional[AzureServicePrincipal] = None
    """The Azure service principal configuration."""

    comment: Optional[str] = None
    """Comment associated with the credential."""

    created_at: Optional[int] = None
    """Time at which this credential was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of credential creator."""

    databricks_gcp_service_account: Optional[DatabricksGcpServiceAccount] = None
    """The Databricks managed GCP service account configuration."""

    full_name: Optional[str] = None
    """The full name of the credential."""

    id: Optional[str] = None
    """The unique identifier of the credential."""

    isolation_mode: Optional[IsolationMode] = None
    """Whether the current securable is accessible from all workspaces or a specific set of workspaces."""

    metastore_id: Optional[str] = None
    """Unique identifier of the parent metastore."""

    name: Optional[str] = None
    """The credential name. The name must be unique among storage and service credentials within the
    metastore."""

    owner: Optional[str] = None
    """Username of current owner of credential."""

    purpose: Optional[CredentialPurpose] = None
    """Indicates the purpose of the credential."""

    read_only: Optional[bool] = None
    """Whether the credential is usable only for read operations. Only applicable when purpose is
    **STORAGE**."""

    updated_at: Optional[int] = None
    """Time at which this credential was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the credential."""

    used_for_managed_storage: Optional[bool] = None
    """Whether this credential is the current metastore's root storage credential. Only applicable when
    purpose is **STORAGE**."""

    def as_dict(self) -> dict:
        """Serializes the CredentialInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role.as_dict()
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity.as_dict()
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account.as_dict()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.id is not None:
            body["id"] = self.id
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode.value
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.purpose is not None:
            body["purpose"] = self.purpose.value
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.used_for_managed_storage is not None:
            body["used_for_managed_storage"] = self.used_for_managed_storage
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CredentialInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.id is not None:
            body["id"] = self.id
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.purpose is not None:
            body["purpose"] = self.purpose
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.used_for_managed_storage is not None:
            body["used_for_managed_storage"] = self.used_for_managed_storage
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CredentialInfo:
        """Deserializes the CredentialInfo from a dictionary."""
        return cls(
            aws_iam_role=_from_dict(d, "aws_iam_role", AwsIamRole),
            azure_managed_identity=_from_dict(d, "azure_managed_identity", AzureManagedIdentity),
            azure_service_principal=_from_dict(d, "azure_service_principal", AzureServicePrincipal),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            databricks_gcp_service_account=_from_dict(d, "databricks_gcp_service_account", DatabricksGcpServiceAccount),
            full_name=d.get("full_name", None),
            id=d.get("id", None),
            isolation_mode=_enum(d, "isolation_mode", IsolationMode),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            purpose=_enum(d, "purpose", CredentialPurpose),
            read_only=d.get("read_only", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            used_for_managed_storage=d.get("used_for_managed_storage", None),
        )


class CredentialPurpose(Enum):
    SERVICE = "SERVICE"
    STORAGE = "STORAGE"


class CredentialType(Enum):
    ANY_STATIC_CREDENTIAL = "ANY_STATIC_CREDENTIAL"
    BEARER_TOKEN = "BEARER_TOKEN"
    EDGEGRID_AKAMAI = "EDGEGRID_AKAMAI"
    OAUTH_ACCESS_TOKEN = "OAUTH_ACCESS_TOKEN"
    OAUTH_M2M = "OAUTH_M2M"
    OAUTH_MTLS = "OAUTH_MTLS"
    OAUTH_REFRESH_TOKEN = "OAUTH_REFRESH_TOKEN"
    OAUTH_RESOURCE_OWNER_PASSWORD = "OAUTH_RESOURCE_OWNER_PASSWORD"
    OAUTH_U2M = "OAUTH_U2M"
    OAUTH_U2M_MAPPING = "OAUTH_U2M_MAPPING"
    OIDC_TOKEN = "OIDC_TOKEN"
    PEM_PRIVATE_KEY = "PEM_PRIVATE_KEY"
    SERVICE_CREDENTIAL = "SERVICE_CREDENTIAL"
    SSWS_TOKEN = "SSWS_TOKEN"
    UNKNOWN_CREDENTIAL_TYPE = "UNKNOWN_CREDENTIAL_TYPE"
    USERNAME_PASSWORD = "USERNAME_PASSWORD"


@dataclass
class CredentialValidationResult:
    message: Optional[str] = None
    """Error message would exist when the result does not equal to **PASS**."""

    result: Optional[ValidateCredentialResult] = None
    """The results of the tested operation."""

    def as_dict(self) -> dict:
        """Serializes the CredentialValidationResult into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.result is not None:
            body["result"] = self.result.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CredentialValidationResult into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.result is not None:
            body["result"] = self.result
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CredentialValidationResult:
        """Deserializes the CredentialValidationResult from a dictionary."""
        return cls(message=d.get("message", None), result=_enum(d, "result", ValidateCredentialResult))


class DataSourceFormat(Enum):
    """Data source format"""

    AVRO = "AVRO"
    BIGQUERY_FORMAT = "BIGQUERY_FORMAT"
    CSV = "CSV"
    DATABRICKS_FORMAT = "DATABRICKS_FORMAT"
    DATABRICKS_ROW_STORE_FORMAT = "DATABRICKS_ROW_STORE_FORMAT"
    DELTA = "DELTA"
    DELTASHARING = "DELTASHARING"
    DELTA_UNIFORM_HUDI = "DELTA_UNIFORM_HUDI"
    DELTA_UNIFORM_ICEBERG = "DELTA_UNIFORM_ICEBERG"
    HIVE = "HIVE"
    ICEBERG = "ICEBERG"
    JSON = "JSON"
    MONGODB_FORMAT = "MONGODB_FORMAT"
    MYSQL_FORMAT = "MYSQL_FORMAT"
    NETSUITE_FORMAT = "NETSUITE_FORMAT"
    ORACLE_FORMAT = "ORACLE_FORMAT"
    ORC = "ORC"
    PARQUET = "PARQUET"
    POSTGRESQL_FORMAT = "POSTGRESQL_FORMAT"
    REDSHIFT_FORMAT = "REDSHIFT_FORMAT"
    SALESFORCE_DATA_CLOUD_FORMAT = "SALESFORCE_DATA_CLOUD_FORMAT"
    SALESFORCE_FORMAT = "SALESFORCE_FORMAT"
    SNOWFLAKE_FORMAT = "SNOWFLAKE_FORMAT"
    SQLDW_FORMAT = "SQLDW_FORMAT"
    SQLSERVER_FORMAT = "SQLSERVER_FORMAT"
    TERADATA_FORMAT = "TERADATA_FORMAT"
    TEXT = "TEXT"
    UNITY_CATALOG = "UNITY_CATALOG"
    VECTOR_INDEX_FORMAT = "VECTOR_INDEX_FORMAT"
    WORKDAY_RAAS_FORMAT = "WORKDAY_RAAS_FORMAT"


@dataclass
class DatabricksGcpServiceAccount:
    """GCP long-lived credential. Databricks-created Google Cloud Storage service account."""

    credential_id: Optional[str] = None
    """The Databricks internal ID that represents this managed identity."""

    email: Optional[str] = None
    """The email of the service account."""

    private_key_id: Optional[str] = None
    """The ID that represents the private key for this Service Account"""

    def as_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccount into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.email is not None:
            body["email"] = self.email
        if self.private_key_id is not None:
            body["private_key_id"] = self.private_key_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccount into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.email is not None:
            body["email"] = self.email
        if self.private_key_id is not None:
            body["private_key_id"] = self.private_key_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatabricksGcpServiceAccount:
        """Deserializes the DatabricksGcpServiceAccount from a dictionary."""
        return cls(
            credential_id=d.get("credential_id", None),
            email=d.get("email", None),
            private_key_id=d.get("private_key_id", None),
        )


@dataclass
class DatabricksGcpServiceAccountRequest:
    """GCP long-lived credential. Databricks-created Google Cloud Storage service account."""

    def as_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccountRequest into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccountRequest into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatabricksGcpServiceAccountRequest:
        """Deserializes the DatabricksGcpServiceAccountRequest from a dictionary."""
        return cls()


@dataclass
class DatabricksGcpServiceAccountResponse:
    """GCP long-lived credential. Databricks-created Google Cloud Storage service account."""

    credential_id: Optional[str] = None
    """The Databricks internal ID that represents this managed identity."""

    email: Optional[str] = None
    """The email of the service account."""

    def as_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccountResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.email is not None:
            body["email"] = self.email
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DatabricksGcpServiceAccountResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.email is not None:
            body["email"] = self.email
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DatabricksGcpServiceAccountResponse:
        """Deserializes the DatabricksGcpServiceAccountResponse from a dictionary."""
        return cls(credential_id=d.get("credential_id", None), email=d.get("email", None))


@dataclass
class DeleteCredentialResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteCredentialResponse:
        """Deserializes the DeleteCredentialResponse from a dictionary."""
        return cls()


@dataclass
class DeleteMcpServiceUserMappedCredentialResponse:
    """Delete returns no resource; a dedicated (empty) response keeps the revoke RPC's shape owned here
    rather than google.protobuf.Empty."""

    def as_dict(self) -> dict:
        """Serializes the DeleteMcpServiceUserMappedCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteMcpServiceUserMappedCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteMcpServiceUserMappedCredentialResponse:
        """Deserializes the DeleteMcpServiceUserMappedCredentialResponse from a dictionary."""
        return cls()


@dataclass
class DeleteMonitorResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteMonitorResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteMonitorResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteMonitorResponse:
        """Deserializes the DeleteMonitorResponse from a dictionary."""
        return cls()


@dataclass
class DeletePolicyResponse:
    def as_dict(self) -> dict:
        """Serializes the DeletePolicyResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeletePolicyResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeletePolicyResponse:
        """Deserializes the DeletePolicyResponse from a dictionary."""
        return cls()


@dataclass
class DeleteRequestExternalLineage:
    """A lineage relationship between a source object and a target object, where at least one of the
    two is an external metadata object. The other object can be a Unity Catalog table, a cloud
    storage path, a model version, or another external metadata object. A relationship is identified
    by its source and target; optional column mappings and key-value properties describe the data
    flow between them."""

    source: ExternalLineageObject
    """Source object of the external lineage relationship."""

    target: ExternalLineageObject
    """Target object of the external lineage relationship."""

    id: Optional[str] = None
    """Unique identifier of the external lineage relationship."""

    def as_dict(self) -> dict:
        """Serializes the DeleteRequestExternalLineage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.id is not None:
            body["id"] = self.id
        if self.source:
            body["source"] = self.source.as_dict()
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteRequestExternalLineage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.id is not None:
            body["id"] = self.id
        if self.source:
            body["source"] = self.source
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteRequestExternalLineage:
        """Deserializes the DeleteRequestExternalLineage from a dictionary."""
        return cls(
            id=d.get("id", None),
            source=_from_dict(d, "source", ExternalLineageObject),
            target=_from_dict(d, "target", ExternalLineageObject),
        )


@dataclass
class DeleteResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteResponse:
        """Deserializes the DeleteResponse from a dictionary."""
        return cls()


@dataclass
class DeleteTableConstraintResponse:
    def as_dict(self) -> dict:
        """Serializes the DeleteTableConstraintResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeleteTableConstraintResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeleteTableConstraintResponse:
        """Deserializes the DeleteTableConstraintResponse from a dictionary."""
        return cls()


@dataclass
class DeltaRuntimePropertiesKvPairs:
    """Properties pertaining to the current state of the delta table as given by the commit server.
    This does not contain **delta.*** (input) properties in **TableInfo.properties**."""

    delta_runtime_properties: Dict[str, str]
    """A map of key-value properties attached to the securable."""

    def as_dict(self) -> dict:
        """Serializes the DeltaRuntimePropertiesKvPairs into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delta_runtime_properties:
            body["delta_runtime_properties"] = self.delta_runtime_properties
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DeltaRuntimePropertiesKvPairs into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delta_runtime_properties:
            body["delta_runtime_properties"] = self.delta_runtime_properties
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DeltaRuntimePropertiesKvPairs:
        """Deserializes the DeltaRuntimePropertiesKvPairs from a dictionary."""
        return cls(delta_runtime_properties=d.get("delta_runtime_properties", None))


class DeltaSharingScopeEnum(Enum):
    INTERNAL = "INTERNAL"
    INTERNAL_AND_EXTERNAL = "INTERNAL_AND_EXTERNAL"


@dataclass
class DenyOptions:
    privileges: List[str]
    """List of privileges to deny. When any of these privileges are requested, the policy will deny
    access if the principal and condition match. Required on create and update."""

    def as_dict(self) -> dict:
        """Serializes the DenyOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.privileges:
            body["privileges"] = [v for v in self.privileges]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DenyOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.privileges:
            body["privileges"] = self.privileges
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DenyOptions:
        """Deserializes the DenyOptions from a dictionary."""
        return cls(privileges=d.get("privileges", None))


@dataclass
class Dependency:
    """A dependency of a SQL object. One of the following fields must be defined: **table**,
    **function**, **connection**, **credential**, **volume**, or **secret**."""

    connection: Optional[ConnectionDependency] = None
    """A dependency on a Unity Catalog connection."""

    credential: Optional[CredentialDependency] = None
    """A dependency on a Unity Catalog credential."""

    function: Optional[FunctionDependency] = None
    """A dependency on a Unity Catalog function."""

    table: Optional[TableDependency] = None
    """A dependency on a Unity Catalog table."""

    def as_dict(self) -> dict:
        """Serializes the Dependency into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connection:
            body["connection"] = self.connection.as_dict()
        if self.credential:
            body["credential"] = self.credential.as_dict()
        if self.function:
            body["function"] = self.function.as_dict()
        if self.table:
            body["table"] = self.table.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Dependency into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connection:
            body["connection"] = self.connection
        if self.credential:
            body["credential"] = self.credential
        if self.function:
            body["function"] = self.function
        if self.table:
            body["table"] = self.table
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Dependency:
        """Deserializes the Dependency from a dictionary."""
        return cls(
            connection=_from_dict(d, "connection", ConnectionDependency),
            credential=_from_dict(d, "credential", CredentialDependency),
            function=_from_dict(d, "function", FunctionDependency),
            table=_from_dict(d, "table", TableDependency),
        )


@dataclass
class DependencyList:
    """A list of dependencies."""

    dependencies: Optional[List[Dependency]] = None
    """Array of dependencies."""

    def as_dict(self) -> dict:
        """Serializes the DependencyList into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dependencies:
            body["dependencies"] = [v.as_dict() for v in self.dependencies]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DependencyList into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dependencies:
            body["dependencies"] = self.dependencies
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DependencyList:
        """Deserializes the DependencyList from a dictionary."""
        return cls(dependencies=_repeated_dict(d, "dependencies", Dependency))


class DestinationType(Enum):
    EMAIL = "EMAIL"
    GENERIC_WEBHOOK = "GENERIC_WEBHOOK"
    MICROSOFT_TEAMS = "MICROSOFT_TEAMS"
    SLACK = "SLACK"
    URL = "URL"


@dataclass
class DisableResponse:
    def as_dict(self) -> dict:
        """Serializes the DisableResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the DisableResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> DisableResponse:
        """Deserializes the DisableResponse from a dictionary."""
        return cls()


@dataclass
class EffectivePermissionsList:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    privilege_assignments: Optional[List[EffectivePrivilegeAssignment]] = None
    """The privileges conveyed to each principal (either directly or via inheritance)"""

    def as_dict(self) -> dict:
        """Serializes the EffectivePermissionsList into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = [v.as_dict() for v in self.privilege_assignments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EffectivePermissionsList into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = self.privilege_assignments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EffectivePermissionsList:
        """Deserializes the EffectivePermissionsList from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            privilege_assignments=_repeated_dict(d, "privilege_assignments", EffectivePrivilegeAssignment),
        )


@dataclass
class EffectivePredictiveOptimizationFlag:
    value: EnablePredictiveOptimization
    """Whether predictive optimization should be enabled for this object and objects under it."""

    inherited_from_name: Optional[str] = None
    """The name of the object from which the flag was inherited. If there was no inheritance, this
    field is left blank."""

    inherited_from_type: Optional[EffectivePredictiveOptimizationFlagInheritedFromType] = None
    """The type of the object from which the flag was inherited. If there was no inheritance, this
    field is left blank."""

    def as_dict(self) -> dict:
        """Serializes the EffectivePredictiveOptimizationFlag into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited_from_name is not None:
            body["inherited_from_name"] = self.inherited_from_name
        if self.inherited_from_type is not None:
            body["inherited_from_type"] = self.inherited_from_type.value
        if self.value is not None:
            body["value"] = self.value.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EffectivePredictiveOptimizationFlag into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited_from_name is not None:
            body["inherited_from_name"] = self.inherited_from_name
        if self.inherited_from_type is not None:
            body["inherited_from_type"] = self.inherited_from_type
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EffectivePredictiveOptimizationFlag:
        """Deserializes the EffectivePredictiveOptimizationFlag from a dictionary."""
        return cls(
            inherited_from_name=d.get("inherited_from_name", None),
            inherited_from_type=_enum(d, "inherited_from_type", EffectivePredictiveOptimizationFlagInheritedFromType),
            value=_enum(d, "value", EnablePredictiveOptimization),
        )


class EffectivePredictiveOptimizationFlagInheritedFromType(Enum):
    CATALOG = "CATALOG"
    SCHEMA = "SCHEMA"


@dataclass
class EffectivePrivilege:
    inherited_from_name: Optional[str] = None
    """The full name of the object that conveys this privilege via inheritance. This field is omitted
    when privilege is not inherited (it's assigned to the securable itself)."""

    inherited_from_type: Optional[SecurableType] = None
    """The type of the object that conveys this privilege via inheritance. This field is omitted when
    privilege is not inherited (it's assigned to the securable itself)."""

    privilege: Optional[Privilege] = None
    """The privilege assigned to the principal."""

    def as_dict(self) -> dict:
        """Serializes the EffectivePrivilege into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inherited_from_name is not None:
            body["inherited_from_name"] = self.inherited_from_name
        if self.inherited_from_type is not None:
            body["inherited_from_type"] = self.inherited_from_type.value
        if self.privilege is not None:
            body["privilege"] = self.privilege.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EffectivePrivilege into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inherited_from_name is not None:
            body["inherited_from_name"] = self.inherited_from_name
        if self.inherited_from_type is not None:
            body["inherited_from_type"] = self.inherited_from_type
        if self.privilege is not None:
            body["privilege"] = self.privilege
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EffectivePrivilege:
        """Deserializes the EffectivePrivilege from a dictionary."""
        return cls(
            inherited_from_name=d.get("inherited_from_name", None),
            inherited_from_type=_enum(d, "inherited_from_type", SecurableType),
            privilege=_enum(d, "privilege", Privilege),
        )


@dataclass
class EffectivePrivilegeAssignment:
    principal: Optional[str] = None
    """The principal (user email address or group name)."""

    privileges: Optional[List[EffectivePrivilege]] = None
    """The privileges conveyed to the principal (either directly or via inheritance)."""

    def as_dict(self) -> dict:
        """Serializes the EffectivePrivilegeAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.principal is not None:
            body["principal"] = self.principal
        if self.privileges:
            body["privileges"] = [v.as_dict() for v in self.privileges]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EffectivePrivilegeAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.principal is not None:
            body["principal"] = self.principal
        if self.privileges:
            body["privileges"] = self.privileges
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EffectivePrivilegeAssignment:
        """Deserializes the EffectivePrivilegeAssignment from a dictionary."""
        return cls(principal=d.get("principal", None), privileges=_repeated_dict(d, "privileges", EffectivePrivilege))


class EnablePredictiveOptimization(Enum):
    DISABLE = "DISABLE"
    ENABLE = "ENABLE"
    INHERIT = "INHERIT"


@dataclass
class EnableResponse:
    def as_dict(self) -> dict:
        """Serializes the EnableResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EnableResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EnableResponse:
        """Deserializes the EnableResponse from a dictionary."""
        return cls()


@dataclass
class EncryptionDetails:
    """Encryption options that apply to clients connecting to cloud storage."""

    sse_encryption_details: Optional[SseEncryptionDetails] = None
    """Server-Side Encryption properties for clients communicating with AWS s3."""

    def as_dict(self) -> dict:
        """Serializes the EncryptionDetails into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.sse_encryption_details:
            body["sse_encryption_details"] = self.sse_encryption_details.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EncryptionDetails into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.sse_encryption_details:
            body["sse_encryption_details"] = self.sse_encryption_details
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EncryptionDetails:
        """Deserializes the EncryptionDetails from a dictionary."""
        return cls(sse_encryption_details=_from_dict(d, "sse_encryption_details", SseEncryptionDetails))


@dataclass
class EncryptionSettings:
    """Encryption Settings are used to carry metadata for securable encryption at rest. Currently used
    for catalogs, we can use the information supplied here to interact with a CMK."""

    azure_encryption_settings: Optional[AzureEncryptionSettings] = None
    """optional Azure settings - only required if an Azure CMK is used."""

    azure_key_vault_key_id: Optional[str] = None
    """the AKV URL in Azure, null otherwise."""

    customer_managed_key_id: Optional[str] = None
    """the CMK uuid in AWS and GCP, null otherwise."""

    def as_dict(self) -> dict:
        """Serializes the EncryptionSettings into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.azure_encryption_settings:
            body["azure_encryption_settings"] = self.azure_encryption_settings.as_dict()
        if self.azure_key_vault_key_id is not None:
            body["azure_key_vault_key_id"] = self.azure_key_vault_key_id
        if self.customer_managed_key_id is not None:
            body["customer_managed_key_id"] = self.customer_managed_key_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EncryptionSettings into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.azure_encryption_settings:
            body["azure_encryption_settings"] = self.azure_encryption_settings
        if self.azure_key_vault_key_id is not None:
            body["azure_key_vault_key_id"] = self.azure_key_vault_key_id
        if self.customer_managed_key_id is not None:
            body["customer_managed_key_id"] = self.customer_managed_key_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EncryptionSettings:
        """Deserializes the EncryptionSettings from a dictionary."""
        return cls(
            azure_encryption_settings=_from_dict(d, "azure_encryption_settings", AzureEncryptionSettings),
            azure_key_vault_key_id=d.get("azure_key_vault_key_id", None),
            customer_managed_key_id=d.get("customer_managed_key_id", None),
        )


@dataclass
class EntityTagAssignment:
    """Represents a tag assignment to an entity"""

    entity_name: str
    """The fully qualified name of the entity to which the tag is assigned"""

    tag_key: str
    """The key of the tag"""

    entity_type: str
    """The type of the entity to which the tag is assigned."""

    source_type: Optional[TagAssignmentSourceType] = None
    """The source type of the tag assignment, e.g., user-assigned or system-assigned"""

    tag_value: Optional[str] = None
    """The value of the tag"""

    update_time: Optional[Timestamp] = None
    """The timestamp when the tag assignment was last updated"""

    updated_by: Optional[str] = None
    """The user or principal who updated the tag assignment"""

    def as_dict(self) -> dict:
        """Serializes the EntityTagAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_name is not None:
            body["entity_name"] = self.entity_name
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.source_type is not None:
            body["source_type"] = self.source_type.value
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        if self.tag_value is not None:
            body["tag_value"] = self.tag_value
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EntityTagAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_name is not None:
            body["entity_name"] = self.entity_name
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.source_type is not None:
            body["source_type"] = self.source_type
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        if self.tag_value is not None:
            body["tag_value"] = self.tag_value
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EntityTagAssignment:
        """Deserializes the EntityTagAssignment from a dictionary."""
        return cls(
            entity_name=d.get("entity_name", None),
            entity_type=d.get("entity_type", None),
            source_type=_enum(d, "source_type", TagAssignmentSourceType),
            tag_key=d.get("tag_key", None),
            tag_value=d.get("tag_value", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class EnvironmentSettings:
    environment_version: Optional[str] = None

    java_dependencies: Optional[List[str]] = None

    def as_dict(self) -> dict:
        """Serializes the EnvironmentSettings into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.environment_version is not None:
            body["environment_version"] = self.environment_version
        if self.java_dependencies:
            body["java_dependencies"] = [v for v in self.java_dependencies]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the EnvironmentSettings into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.environment_version is not None:
            body["environment_version"] = self.environment_version
        if self.java_dependencies:
            body["java_dependencies"] = self.java_dependencies
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> EnvironmentSettings:
        """Deserializes the EnvironmentSettings from a dictionary."""
        return cls(
            environment_version=d.get("environment_version", None), java_dependencies=d.get("java_dependencies", None)
        )


@dataclass
class ExternalLineageExternalMetadata:
    """An external metadata object at one end of an external lineage relationship."""

    name: Optional[str] = None
    """Name of the external metadata object."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageExternalMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageExternalMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageExternalMetadata:
        """Deserializes the ExternalLineageExternalMetadata from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class ExternalLineageExternalMetadataInfo:
    """Represents the external metadata object in the lineage event."""

    entity_type: Optional[str] = None
    """Type of entity represented by the external metadata object."""

    event_time: Optional[str] = None
    """Timestamp of the lineage event."""

    name: Optional[str] = None
    """Name of the external metadata object."""

    system_type: Optional[SystemType] = None
    """Type of external system."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageExternalMetadataInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.name is not None:
            body["name"] = self.name
        if self.system_type is not None:
            body["system_type"] = self.system_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageExternalMetadataInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.name is not None:
            body["name"] = self.name
        if self.system_type is not None:
            body["system_type"] = self.system_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageExternalMetadataInfo:
        """Deserializes the ExternalLineageExternalMetadataInfo from a dictionary."""
        return cls(
            entity_type=d.get("entity_type", None),
            event_time=d.get("event_time", None),
            name=d.get("name", None),
            system_type=_enum(d, "system_type", SystemType),
        )


@dataclass
class ExternalLineageFileInfo:
    """Represents the path information in the lineage event."""

    event_time: Optional[str] = None
    """Timestamp of the lineage event."""

    path: Optional[str] = None
    """URL of the path."""

    securable_name: Optional[str] = None
    """The full name of the securable on the path."""

    securable_type: Optional[str] = None
    """The securable type of the securable on the path."""

    storage_location: Optional[str] = None
    """The storage location associated with securable on the path."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageFileInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.path is not None:
            body["path"] = self.path
        if self.securable_name is not None:
            body["securable_name"] = self.securable_name
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageFileInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.path is not None:
            body["path"] = self.path
        if self.securable_name is not None:
            body["securable_name"] = self.securable_name
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageFileInfo:
        """Deserializes the ExternalLineageFileInfo from a dictionary."""
        return cls(
            event_time=d.get("event_time", None),
            path=d.get("path", None),
            securable_name=d.get("securable_name", None),
            securable_type=d.get("securable_type", None),
            storage_location=d.get("storage_location", None),
        )


@dataclass
class ExternalLineageInfo:
    """Lineage response containing lineage information of a data asset."""

    external_lineage_info: Optional[ExternalLineageRelationshipInfo] = None
    """Information about the edge metadata of the external lineage relationship."""

    external_metadata_info: Optional[ExternalLineageExternalMetadataInfo] = None
    """Information about external metadata involved in the lineage relationship."""

    file_info: Optional[ExternalLineageFileInfo] = None
    """Information about the file involved in the lineage relationship."""

    model_info: Optional[ExternalLineageModelVersionInfo] = None
    """Information about the model version involved in the lineage relationship."""

    table_info: Optional[ExternalLineageTableInfo] = None
    """Information about the table involved in the lineage relationship."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_lineage_info:
            body["external_lineage_info"] = self.external_lineage_info.as_dict()
        if self.external_metadata_info:
            body["external_metadata_info"] = self.external_metadata_info.as_dict()
        if self.file_info:
            body["file_info"] = self.file_info.as_dict()
        if self.model_info:
            body["model_info"] = self.model_info.as_dict()
        if self.table_info:
            body["table_info"] = self.table_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_lineage_info:
            body["external_lineage_info"] = self.external_lineage_info
        if self.external_metadata_info:
            body["external_metadata_info"] = self.external_metadata_info
        if self.file_info:
            body["file_info"] = self.file_info
        if self.model_info:
            body["model_info"] = self.model_info
        if self.table_info:
            body["table_info"] = self.table_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageInfo:
        """Deserializes the ExternalLineageInfo from a dictionary."""
        return cls(
            external_lineage_info=_from_dict(d, "external_lineage_info", ExternalLineageRelationshipInfo),
            external_metadata_info=_from_dict(d, "external_metadata_info", ExternalLineageExternalMetadataInfo),
            file_info=_from_dict(d, "file_info", ExternalLineageFileInfo),
            model_info=_from_dict(d, "model_info", ExternalLineageModelVersionInfo),
            table_info=_from_dict(d, "table_info", ExternalLineageTableInfo),
        )


@dataclass
class ExternalLineageModelVersion:
    """A version of a Unity Catalog registered model at one end of an external lineage relationship."""

    name: Optional[str] = None
    """Full name of the registered model, in the form ``catalog.schema.model``."""

    version: Optional[str] = None
    """Version number of the model, as a string."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageModelVersion into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageModelVersion into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageModelVersion:
        """Deserializes the ExternalLineageModelVersion from a dictionary."""
        return cls(name=d.get("name", None), version=d.get("version", None))


@dataclass
class ExternalLineageModelVersionInfo:
    """Represents the model version information in the lineage event."""

    event_time: Optional[str] = None
    """Timestamp of the lineage event."""

    model_name: Optional[str] = None
    """Name of the model."""

    version: Optional[int] = None
    """Version number of the model."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageModelVersionInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageModelVersionInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageModelVersionInfo:
        """Deserializes the ExternalLineageModelVersionInfo from a dictionary."""
        return cls(
            event_time=d.get("event_time", None), model_name=d.get("model_name", None), version=_int64(d, "version")
        )


@dataclass
class ExternalLineageObject:
    """An object at one end of an external lineage relationship. Exactly one of the fields is set."""

    external_metadata: Optional[ExternalLineageExternalMetadata] = None
    """An external metadata object registered in Unity Catalog."""

    model_version: Optional[ExternalLineageModelVersion] = None
    """A version of a Unity Catalog registered model."""

    path: Optional[ExternalLineagePath] = None
    """A cloud storage path registered in Unity Catalog, i.e. under a table, volume, or external
    location."""

    table: Optional[ExternalLineageTable] = None
    """A Unity Catalog table."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageObject into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_metadata:
            body["external_metadata"] = self.external_metadata.as_dict()
        if self.model_version:
            body["model_version"] = self.model_version.as_dict()
        if self.path:
            body["path"] = self.path.as_dict()
        if self.table:
            body["table"] = self.table.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageObject into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_metadata:
            body["external_metadata"] = self.external_metadata
        if self.model_version:
            body["model_version"] = self.model_version
        if self.path:
            body["path"] = self.path
        if self.table:
            body["table"] = self.table
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageObject:
        """Deserializes the ExternalLineageObject from a dictionary."""
        return cls(
            external_metadata=_from_dict(d, "external_metadata", ExternalLineageExternalMetadata),
            model_version=_from_dict(d, "model_version", ExternalLineageModelVersion),
            path=_from_dict(d, "path", ExternalLineagePath),
            table=_from_dict(d, "table", ExternalLineageTable),
        )


@dataclass
class ExternalLineagePath:
    """A cloud storage path at one end of an external lineage relationship."""

    url: Optional[str] = None
    """URL of the cloud storage path. The path must be registered in Unity Catalog, i.e. under a table,
    volume, or external location."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineagePath into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineagePath into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineagePath:
        """Deserializes the ExternalLineagePath from a dictionary."""
        return cls(url=d.get("url", None))


@dataclass
class ExternalLineageRelationship:
    """A lineage relationship between a source object and a target object, where at least one of the
    two is an external metadata object. The other object can be a Unity Catalog table, a cloud
    storage path, a model version, or another external metadata object. A relationship is identified
    by its source and target; optional column mappings and key-value properties describe the data
    flow between them."""

    source: ExternalLineageObject
    """Source object of the external lineage relationship."""

    target: ExternalLineageObject
    """Target object of the external lineage relationship."""

    columns: Optional[List[ColumnRelationship]] = None
    """List of column relationships between source and target objects. The combined size of all source
    and target column names is limited."""

    id: Optional[str] = None
    """Unique identifier of the external lineage relationship."""

    properties: Optional[Dict[str, str]] = None
    """Key-value properties associated with the external lineage relationship. The combined length of
    all keys and values must not exceed 5000 characters."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageRelationship into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source.as_dict()
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageRelationship into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns:
            body["columns"] = self.columns
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageRelationship:
        """Deserializes the ExternalLineageRelationship from a dictionary."""
        return cls(
            columns=_repeated_dict(d, "columns", ColumnRelationship),
            id=d.get("id", None),
            properties=d.get("properties", None),
            source=_from_dict(d, "source", ExternalLineageObject),
            target=_from_dict(d, "target", ExternalLineageObject),
        )


@dataclass
class ExternalLineageRelationshipInfo:
    """A lineage relationship between a source object and a target object, where at least one of the
    two is an external metadata object. The other object can be a Unity Catalog table, a cloud
    storage path, a model version, or another external metadata object. A relationship is identified
    by its source and target; optional column mappings and key-value properties describe the data
    flow between them."""

    source: ExternalLineageObject
    """Source object of the external lineage relationship."""

    target: ExternalLineageObject
    """Target object of the external lineage relationship."""

    columns: Optional[List[ColumnRelationship]] = None
    """List of column relationships between source and target objects. The combined size of all source
    and target column names is limited."""

    id: Optional[str] = None
    """Unique identifier of the external lineage relationship."""

    properties: Optional[Dict[str, str]] = None
    """Key-value properties associated with the external lineage relationship. The combined length of
    all keys and values must not exceed 5000 characters."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageRelationshipInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source.as_dict()
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageRelationshipInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns:
            body["columns"] = self.columns
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageRelationshipInfo:
        """Deserializes the ExternalLineageRelationshipInfo from a dictionary."""
        return cls(
            columns=_repeated_dict(d, "columns", ColumnRelationship),
            id=d.get("id", None),
            properties=d.get("properties", None),
            source=_from_dict(d, "source", ExternalLineageObject),
            target=_from_dict(d, "target", ExternalLineageObject),
        )


@dataclass
class ExternalLineageTable:
    """A Unity Catalog table at one end of an external lineage relationship."""

    name: Optional[str] = None
    """Full name of the table, in the form ``catalog.schema.table``."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageTable into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageTable into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageTable:
        """Deserializes the ExternalLineageTable from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class ExternalLineageTableInfo:
    """Represents the table information in the lineage event."""

    catalog_name: Optional[str] = None
    """Name of Catalog."""

    event_time: Optional[str] = None
    """Timestamp of the lineage event."""

    name: Optional[str] = None
    """Name of Table."""

    schema_name: Optional[str] = None
    """Name of Schema."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLineageTableInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.name is not None:
            body["name"] = self.name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLineageTableInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.event_time is not None:
            body["event_time"] = self.event_time
        if self.name is not None:
            body["name"] = self.name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLineageTableInfo:
        """Deserializes the ExternalLineageTableInfo from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            event_time=d.get("event_time", None),
            name=d.get("name", None),
            schema_name=d.get("schema_name", None),
        )


@dataclass
class ExternalLocationInfo:
    """An external location combines a cloud storage path with a storage credential that authorizes
    access to that path. Privileges granted on the external location control which users and groups
    can access the cloud storage path, for example to create external tables, external volumes, or
    managed storage locations under it."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    created_at: Optional[int] = None
    """Time at which this external location was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of external location creator."""

    credential_id: Optional[str] = None
    """Unique ID of the location's storage credential."""

    credential_name: Optional[str] = None
    """Name of the storage credential used with this location."""

    effective_enable_file_events: Optional[bool] = None
    """The effective value of ``enable_file_events`` after applying server-side defaults."""

    effective_file_event_queue: Optional[FileEventQueue] = None
    """The effective file event queue configuration after applying server-side defaults. Always
    populated when a queue is provisioned, regardless of whether the user explicitly set
    ``enable_file_events``. Use this field instead of ``file_event_queue`` for reading the actual
    queue state."""

    enable_file_events: Optional[bool] = None
    """Whether to enable file events on this external location. Defaults to ``true``. Set to ``false``
    to disable file events. The actual applied value may differ due to server-side defaults; check
    ``effective_enable_file_events`` for the effective state."""

    encryption_details: Optional[EncryptionDetails] = None
    """Encryption options that apply to clients connecting to cloud storage."""

    fallback: Optional[bool] = None
    """Indicates whether fallback mode is enabled for this external location. When fallback mode is
    enabled, the access to the location falls back to cluster credentials if UC credentials are not
    sufficient."""

    file_event_queue: Optional[FileEventQueue] = None
    """File event queue settings. When ``enable_file_events`` is ``true``, exactly one of the queue
    options must be set. Must be omitted when ``enable_file_events`` is ``false``."""

    isolation_mode: Optional[IsolationMode] = None
    """Whether the current securable is accessible from all workspaces or a specific set of workspaces.
    Cannot be set when creating an external location."""

    metastore_id: Optional[str] = None
    """Unique identifier of metastore hosting the external location."""

    name: Optional[str] = None
    """Name of the external location."""

    owner: Optional[str] = None
    """The owner of the external location."""

    read_only: Optional[bool] = None
    """Indicates whether the external location is read-only."""

    updated_at: Optional[int] = None
    """Time at which this external location was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the external location."""

    url: Optional[str] = None
    """URL of the cloud storage path that the external location points to, including the scheme (for
    example ``s3://``, ``abfss://``, or ``gs://``)."""

    def as_dict(self) -> dict:
        """Serializes the ExternalLocationInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.credential_name is not None:
            body["credential_name"] = self.credential_name
        if self.effective_enable_file_events is not None:
            body["effective_enable_file_events"] = self.effective_enable_file_events
        if self.effective_file_event_queue:
            body["effective_file_event_queue"] = self.effective_file_event_queue.as_dict()
        if self.enable_file_events is not None:
            body["enable_file_events"] = self.enable_file_events
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details.as_dict()
        if self.fallback is not None:
            body["fallback"] = self.fallback
        if self.file_event_queue:
            body["file_event_queue"] = self.file_event_queue.as_dict()
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode.value
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalLocationInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.credential_id is not None:
            body["credential_id"] = self.credential_id
        if self.credential_name is not None:
            body["credential_name"] = self.credential_name
        if self.effective_enable_file_events is not None:
            body["effective_enable_file_events"] = self.effective_enable_file_events
        if self.effective_file_event_queue:
            body["effective_file_event_queue"] = self.effective_file_event_queue
        if self.enable_file_events is not None:
            body["enable_file_events"] = self.enable_file_events
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details
        if self.fallback is not None:
            body["fallback"] = self.fallback
        if self.file_event_queue:
            body["file_event_queue"] = self.file_event_queue
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalLocationInfo:
        """Deserializes the ExternalLocationInfo from a dictionary."""
        return cls(
            browse_only=d.get("browse_only", None),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            credential_id=d.get("credential_id", None),
            credential_name=d.get("credential_name", None),
            effective_enable_file_events=d.get("effective_enable_file_events", None),
            effective_file_event_queue=_from_dict(d, "effective_file_event_queue", FileEventQueue),
            enable_file_events=d.get("enable_file_events", None),
            encryption_details=_from_dict(d, "encryption_details", EncryptionDetails),
            fallback=d.get("fallback", None),
            file_event_queue=_from_dict(d, "file_event_queue", FileEventQueue),
            isolation_mode=_enum(d, "isolation_mode", IsolationMode),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            read_only=d.get("read_only", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            url=d.get("url", None),
        )


@dataclass
class ExternalMetadata:
    """Metadata about an object that lives outside of Databricks, such as a Kafka topic, a Tableau
    dashboard, or a Salesforce table. An external metadata object is a Unity Catalog securable that
    can be the source or the target of external lineage relationships, so that data flows into and
    out of Databricks appear in the Unity Catalog lineage graph. See `External lineage
    <https://docs.databricks.com/aws/en/data-governance/unity-catalog/external-lineage>`__."""

    name: str
    """Name of the external metadata object. The name is unique within the metastore, must follow the
    `Unity Catalog naming requirements
    <https://docs.databricks.com/aws/en/data-governance/unity-catalog/requirements#naming-requirements>`__,
    and is stored in lowercase. It cannot be changed after creation, and external lineage
    relationships refer to the object by this name."""

    system_type: SystemType
    """Type of the external system that holds the object. Use ``OTHER`` for a system that is not in the
    list."""

    entity_type: str
    """Type of the object within the external system, such as a table, a report, or a dashboard. The
    value is free-form text of at most 255 characters."""

    columns: Optional[List[str]] = None
    """Names of the columns of the object, used for column-level mappings in external lineage
    relationships. Column names must be unique within the list, and the combined size of all column
    names is limited."""

    create_time: Optional[str] = None
    """Time at which this external metadata object was created."""

    created_by: Optional[str] = None
    """Username of external metadata object creator."""

    description: Optional[str] = None
    """User-provided free-form text description of the object. The description must not exceed 5000
    characters."""

    id: Optional[str] = None
    """Unique identifier of the external metadata object. The ID is a UUID that the system assigns on
    creation."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    owner: Optional[str] = None
    """Owner of the external metadata object. Defaults to the creator. To change the owner, send an
    update whose update mask includes ``owner``."""

    properties: Optional[Dict[str, str]] = None
    """Key-value properties attached to the object. Keys and values must be non-empty, and the combined
    length of all keys and values must not exceed 5000 characters."""

    update_time: Optional[str] = None
    """Time at which this external metadata object was last modified."""

    updated_by: Optional[str] = None
    """Username of user who last modified external metadata object."""

    url: Optional[str] = None
    """URL of the object in the external system. When set, lineage graph viewers can follow it to the
    external asset. The URL must not exceed 2048 characters."""

    def as_dict(self) -> dict:
        """Serializes the ExternalMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns:
            body["columns"] = [v for v in self.columns]
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.id is not None:
            body["id"] = self.id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.system_type is not None:
            body["system_type"] = self.system_type.value
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ExternalMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns:
            body["columns"] = self.columns
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.entity_type is not None:
            body["entity_type"] = self.entity_type
        if self.id is not None:
            body["id"] = self.id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.system_type is not None:
            body["system_type"] = self.system_type
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ExternalMetadata:
        """Deserializes the ExternalMetadata from a dictionary."""
        return cls(
            columns=d.get("columns", None),
            create_time=d.get("create_time", None),
            created_by=d.get("created_by", None),
            description=d.get("description", None),
            entity_type=d.get("entity_type", None),
            id=d.get("id", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            properties=d.get("properties", None),
            system_type=_enum(d, "system_type", SystemType),
            update_time=d.get("update_time", None),
            updated_by=d.get("updated_by", None),
            url=d.get("url", None),
        )


@dataclass
class FailedStatus:
    """Detailed status of an online table. Shown if the online table is in the OFFLINE_FAILED or the
    ONLINE_PIPELINE_FAILED state."""

    last_processed_commit_version: Optional[int] = None
    """The last source table Delta version that was synced to the online table. Note that this Delta
    version may only be partially synced to the online table. Only populated if the table is still
    online and available for serving."""

    timestamp: Optional[str] = None
    """The timestamp of the last time any data was synchronized from the source table to the online
    table. Only populated if the table is still online and available for serving."""

    def as_dict(self) -> dict:
        """Serializes the FailedStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FailedStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FailedStatus:
        """Deserializes the FailedStatus from a dictionary."""
        return cls(
            last_processed_commit_version=_int64(d, "last_processed_commit_version"), timestamp=d.get("timestamp", None)
        )


@dataclass
class FileEventQueue:
    managed_aqs: Optional[AzureQueueStorage] = None

    managed_pubsub: Optional[GcpPubsub] = None

    managed_sqs: Optional[AwsSqsQueue] = None

    provided_aqs: Optional[AzureQueueStorage] = None

    provided_pubsub: Optional[GcpPubsub] = None

    provided_sqs: Optional[AwsSqsQueue] = None

    def as_dict(self) -> dict:
        """Serializes the FileEventQueue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.managed_aqs:
            body["managed_aqs"] = self.managed_aqs.as_dict()
        if self.managed_pubsub:
            body["managed_pubsub"] = self.managed_pubsub.as_dict()
        if self.managed_sqs:
            body["managed_sqs"] = self.managed_sqs.as_dict()
        if self.provided_aqs:
            body["provided_aqs"] = self.provided_aqs.as_dict()
        if self.provided_pubsub:
            body["provided_pubsub"] = self.provided_pubsub.as_dict()
        if self.provided_sqs:
            body["provided_sqs"] = self.provided_sqs.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FileEventQueue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.managed_aqs:
            body["managed_aqs"] = self.managed_aqs
        if self.managed_pubsub:
            body["managed_pubsub"] = self.managed_pubsub
        if self.managed_sqs:
            body["managed_sqs"] = self.managed_sqs
        if self.provided_aqs:
            body["provided_aqs"] = self.provided_aqs
        if self.provided_pubsub:
            body["provided_pubsub"] = self.provided_pubsub
        if self.provided_sqs:
            body["provided_sqs"] = self.provided_sqs
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FileEventQueue:
        """Deserializes the FileEventQueue from a dictionary."""
        return cls(
            managed_aqs=_from_dict(d, "managed_aqs", AzureQueueStorage),
            managed_pubsub=_from_dict(d, "managed_pubsub", GcpPubsub),
            managed_sqs=_from_dict(d, "managed_sqs", AwsSqsQueue),
            provided_aqs=_from_dict(d, "provided_aqs", AzureQueueStorage),
            provided_pubsub=_from_dict(d, "provided_pubsub", GcpPubsub),
            provided_sqs=_from_dict(d, "provided_sqs", AwsSqsQueue),
        )


@dataclass
class ForeignKeyConstraint:
    name: str
    """The name of the constraint."""

    child_columns: List[str]
    """Column names for this constraint."""

    parent_table: str
    """The full name of the parent constraint."""

    parent_columns: List[str]
    """Column names for this constraint."""

    rely: Optional[bool] = None
    """True if the constraint is RELY, false or unset if NORELY."""

    def as_dict(self) -> dict:
        """Serializes the ForeignKeyConstraint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.child_columns:
            body["child_columns"] = [v for v in self.child_columns]
        if self.name is not None:
            body["name"] = self.name
        if self.parent_columns:
            body["parent_columns"] = [v for v in self.parent_columns]
        if self.parent_table is not None:
            body["parent_table"] = self.parent_table
        if self.rely is not None:
            body["rely"] = self.rely
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ForeignKeyConstraint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.child_columns:
            body["child_columns"] = self.child_columns
        if self.name is not None:
            body["name"] = self.name
        if self.parent_columns:
            body["parent_columns"] = self.parent_columns
        if self.parent_table is not None:
            body["parent_table"] = self.parent_table
        if self.rely is not None:
            body["rely"] = self.rely
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ForeignKeyConstraint:
        """Deserializes the ForeignKeyConstraint from a dictionary."""
        return cls(
            child_columns=d.get("child_columns", None),
            name=d.get("name", None),
            parent_columns=d.get("parent_columns", None),
            parent_table=d.get("parent_table", None),
            rely=d.get("rely", None),
        )


@dataclass
class FunctionArgExpression:
    """An expression that is evaluated at query time against per-request context. New variants (e.g.,
    identity attributes) are added as additional oneof cases."""

    tag_introspection: Optional[TagIntrospectionExpression] = None
    """An expression that introspects tags at query time."""

    def as_dict(self) -> dict:
        """Serializes the FunctionArgExpression into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.tag_introspection:
            body["tag_introspection"] = self.tag_introspection.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionArgExpression into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.tag_introspection:
            body["tag_introspection"] = self.tag_introspection
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionArgExpression:
        """Deserializes the FunctionArgExpression from a dictionary."""
        return cls(tag_introspection=_from_dict(d, "tag_introspection", TagIntrospectionExpression))


@dataclass
class FunctionArgument:
    alias: Optional[str] = None
    """The alias of a matched column."""

    constant: Optional[str] = None
    """A constant literal."""

    function_arg_expression: Optional[FunctionArgExpression] = None
    """An expression evaluated at query time. Wraps per-request expression variants (e.g., tag
    introspection) so new variants can be added without extending the FunctionArgument oneof."""

    def as_dict(self) -> dict:
        """Serializes the FunctionArgument into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.alias is not None:
            body["alias"] = self.alias
        if self.constant is not None:
            body["constant"] = self.constant
        if self.function_arg_expression:
            body["function_arg_expression"] = self.function_arg_expression.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionArgument into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.alias is not None:
            body["alias"] = self.alias
        if self.constant is not None:
            body["constant"] = self.constant
        if self.function_arg_expression:
            body["function_arg_expression"] = self.function_arg_expression
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionArgument:
        """Deserializes the FunctionArgument from a dictionary."""
        return cls(
            alias=d.get("alias", None),
            constant=d.get("constant", None),
            function_arg_expression=_from_dict(d, "function_arg_expression", FunctionArgExpression),
        )


@dataclass
class FunctionDependency:
    """A function that is dependent on a SQL object."""

    function_full_name: str
    """Full name of the dependent function, in the form of
    **catalog_name**.**schema_name**.**function_name**."""

    def as_dict(self) -> dict:
        """Serializes the FunctionDependency into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_full_name is not None:
            body["function_full_name"] = self.function_full_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionDependency into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_full_name is not None:
            body["function_full_name"] = self.function_full_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionDependency:
        """Deserializes the FunctionDependency from a dictionary."""
        return cls(function_full_name=d.get("function_full_name", None))


@dataclass
class FunctionInfo:
    """A user-defined function (UDF) registered in Unity Catalog. A function belongs to a schema and is
    referenced as catalog_name.schema_name.function_name. Its body is either a SQL expression or
    query, or source code in an external language such as Python. See
    https://docs.databricks.com/aws/en/udf/unity-catalog for an overview."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_name: Optional[str] = None
    """Name of parent Catalog."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    created_at: Optional[int] = None
    """Time at which this function was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of function creator."""

    data_type: Optional[ColumnTypeName] = None
    """Data type of the value the function returns. A table function uses TABLE_TYPE and describes its
    result columns in return_params, except for a polymorphic Python UDTF, which omits them."""

    external_language: Optional[str] = None
    """Language of the function body for an EXTERNAL function. It is required when routine_body is
    EXTERNAL."""

    external_name: Optional[str] = None
    """Name of the function in its external language. It is reserved for future use."""

    full_data_type: Optional[str] = None
    """Return data type of the function in SQL syntax, including any type parameters such as precision
    and scale."""

    full_name: Optional[str] = None
    """Full name of Function, in form of **catalog_name**.**schema_name**.**function_name**"""

    function_id: Optional[str] = None
    """Id of Function, relative to parent schema."""

    input_params: Optional[FunctionParameterInfos] = None
    """Input parameters of the function. When it is set, parameters must contain at least one entry. A
    function that takes no arguments omits input_params, even though the Create request schema marks
    it as required."""

    is_deterministic: Optional[bool] = None
    """Whether the function returns the same result for the same arguments. It corresponds to the
    DETERMINISTIC characteristic of CREATE FUNCTION."""

    is_null_call: Optional[bool] = None
    """Whether the function is a null-call function in the sense of the SQL standard, which returns
    NULL whenever any argument is NULL."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    name: Optional[str] = None
    """Name of function, relative to parent schema."""

    owner: Optional[str] = None
    """Username of current owner of the function."""

    parameter_style: Optional[FunctionInfoParameterStyle] = None
    """How arguments are passed to the function body. S means that each argument is passed as a single
    scalar value."""

    properties: Optional[str] = None
    """JSON-serialized key-value pair map, encoded (escaped) as a string."""

    return_params: Optional[FunctionParameterInfos] = None
    """Result columns of a table function. Set it when data_type is TABLE_TYPE, except for a
    polymorphic Python UDTF (an EXTERNAL Python function with full_data_type "()"), which must not
    set it."""

    routine_body: Optional[FunctionInfoRoutineBody] = None
    """Language of the function body. SQL means that routine_definition holds a SQL expression or
    query. EXTERNAL means that it holds source code in the language named by external_language, and
    sql_data_access must then be NO_SQL."""

    routine_definition: Optional[str] = None
    """Body of the function. For a SQL function it is the expression or query that computes the result;
    for an EXTERNAL function it is the source code of the function. It is omitted when the caller
    can only browse the function."""

    routine_dependencies: Optional[DependencyList] = None
    """Function dependencies. For external UDFs, dependencies may contain only credential, secret, or
    volume objects."""

    schema_name: Optional[str] = None
    """Name of parent Schema relative to its parent Catalog."""

    security_type: Optional[FunctionInfoSecurityType] = None
    """Whose privileges the function body runs with. DEFINER runs it with the privileges of the
    function owner."""

    specific_name: Optional[str] = None
    """Specific name of the function. Set it to the same value as name."""

    sql_data_access: Optional[FunctionInfoSqlDataAccess] = None
    """How the function body interacts with SQL data. CONTAINS_SQL means that the body contains SQL but
    reads no table or view, READS_SQL_DATA means that it reads a table or view, and NO_SQL is
    required for EXTERNAL functions."""

    sql_path: Optional[str] = None
    """List of schemas whose objects can be referenced without qualification."""

    updated_at: Optional[int] = None
    """Time at which this function was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the function."""

    def as_dict(self) -> dict:
        """Serializes the FunctionInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.data_type is not None:
            body["data_type"] = self.data_type.value
        if self.external_language is not None:
            body["external_language"] = self.external_language
        if self.external_name is not None:
            body["external_name"] = self.external_name
        if self.full_data_type is not None:
            body["full_data_type"] = self.full_data_type
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.function_id is not None:
            body["function_id"] = self.function_id
        if self.input_params:
            body["input_params"] = self.input_params.as_dict()
        if self.is_deterministic is not None:
            body["is_deterministic"] = self.is_deterministic
        if self.is_null_call is not None:
            body["is_null_call"] = self.is_null_call
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.parameter_style is not None:
            body["parameter_style"] = self.parameter_style.value
        if self.properties is not None:
            body["properties"] = self.properties
        if self.return_params:
            body["return_params"] = self.return_params.as_dict()
        if self.routine_body is not None:
            body["routine_body"] = self.routine_body.value
        if self.routine_definition is not None:
            body["routine_definition"] = self.routine_definition
        if self.routine_dependencies:
            body["routine_dependencies"] = self.routine_dependencies.as_dict()
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.security_type is not None:
            body["security_type"] = self.security_type.value
        if self.specific_name is not None:
            body["specific_name"] = self.specific_name
        if self.sql_data_access is not None:
            body["sql_data_access"] = self.sql_data_access.value
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.data_type is not None:
            body["data_type"] = self.data_type
        if self.external_language is not None:
            body["external_language"] = self.external_language
        if self.external_name is not None:
            body["external_name"] = self.external_name
        if self.full_data_type is not None:
            body["full_data_type"] = self.full_data_type
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.function_id is not None:
            body["function_id"] = self.function_id
        if self.input_params:
            body["input_params"] = self.input_params
        if self.is_deterministic is not None:
            body["is_deterministic"] = self.is_deterministic
        if self.is_null_call is not None:
            body["is_null_call"] = self.is_null_call
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.parameter_style is not None:
            body["parameter_style"] = self.parameter_style
        if self.properties is not None:
            body["properties"] = self.properties
        if self.return_params:
            body["return_params"] = self.return_params
        if self.routine_body is not None:
            body["routine_body"] = self.routine_body
        if self.routine_definition is not None:
            body["routine_definition"] = self.routine_definition
        if self.routine_dependencies:
            body["routine_dependencies"] = self.routine_dependencies
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.security_type is not None:
            body["security_type"] = self.security_type
        if self.specific_name is not None:
            body["specific_name"] = self.specific_name
        if self.sql_data_access is not None:
            body["sql_data_access"] = self.sql_data_access
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionInfo:
        """Deserializes the FunctionInfo from a dictionary."""
        return cls(
            browse_only=d.get("browse_only", None),
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            data_type=_enum(d, "data_type", ColumnTypeName),
            external_language=d.get("external_language", None),
            external_name=d.get("external_name", None),
            full_data_type=d.get("full_data_type", None),
            full_name=d.get("full_name", None),
            function_id=d.get("function_id", None),
            input_params=_from_dict(d, "input_params", FunctionParameterInfos),
            is_deterministic=d.get("is_deterministic", None),
            is_null_call=d.get("is_null_call", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            parameter_style=_enum(d, "parameter_style", FunctionInfoParameterStyle),
            properties=d.get("properties", None),
            return_params=_from_dict(d, "return_params", FunctionParameterInfos),
            routine_body=_enum(d, "routine_body", FunctionInfoRoutineBody),
            routine_definition=d.get("routine_definition", None),
            routine_dependencies=_from_dict(d, "routine_dependencies", DependencyList),
            schema_name=d.get("schema_name", None),
            security_type=_enum(d, "security_type", FunctionInfoSecurityType),
            specific_name=d.get("specific_name", None),
            sql_data_access=_enum(d, "sql_data_access", FunctionInfoSqlDataAccess),
            sql_path=d.get("sql_path", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


class FunctionInfoParameterStyle(Enum):
    S = "S"


class FunctionInfoRoutineBody(Enum):
    EXTERNAL = "EXTERNAL"
    SQL = "SQL"


class FunctionInfoSecurityType(Enum):
    DEFINER = "DEFINER"


class FunctionInfoSqlDataAccess(Enum):
    CONTAINS_SQL = "CONTAINS_SQL"
    NO_SQL = "NO_SQL"
    READS_SQL_DATA = "READS_SQL_DATA"


@dataclass
class FunctionParameterInfo:
    name: str
    """Name of Parameter."""

    type_text: str
    """Data type of the parameter in SQL syntax, including any type parameters such as precision and
    scale."""

    type_name: ColumnTypeName
    """Name of type (INT, STRUCT, MAP, etc.)"""

    position: int
    """Zero-based position of the parameter in the parameter list. Positions must be unique and
    consecutive."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    parameter_default: Optional[str] = None
    """Default value of the parameter as a SQL expression, used when a call omits the argument."""

    parameter_mode: Optional[FunctionParameterMode] = None
    """Direction of the parameter. Only IN parameters, which pass a value into the function, are
    supported."""

    parameter_type: Optional[FunctionParameterType] = None
    """Whether the entry is an input parameter (PARAM) or a result column of a table function (COLUMN)."""

    type_interval_type: Optional[str] = None
    """Unit range of the data type for INTERVAL parameters. It is unset for other types."""

    type_json: Optional[str] = None
    """Data type of the parameter as the JSON representation of a Spark SQL struct field, with name,
    type, nullable and metadata keys."""

    type_precision: Optional[int] = None
    """Digits of precision; required on Create for DecimalTypes."""

    type_scale: Optional[int] = None
    """Digits to right of decimal; Required on Create for DecimalTypes."""

    def as_dict(self) -> dict:
        """Serializes the FunctionParameterInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.name is not None:
            body["name"] = self.name
        if self.parameter_default is not None:
            body["parameter_default"] = self.parameter_default
        if self.parameter_mode is not None:
            body["parameter_mode"] = self.parameter_mode.value
        if self.parameter_type is not None:
            body["parameter_type"] = self.parameter_type.value
        if self.position is not None:
            body["position"] = self.position
        if self.type_interval_type is not None:
            body["type_interval_type"] = self.type_interval_type
        if self.type_json is not None:
            body["type_json"] = self.type_json
        if self.type_name is not None:
            body["type_name"] = self.type_name.value
        if self.type_precision is not None:
            body["type_precision"] = self.type_precision
        if self.type_scale is not None:
            body["type_scale"] = self.type_scale
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionParameterInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.name is not None:
            body["name"] = self.name
        if self.parameter_default is not None:
            body["parameter_default"] = self.parameter_default
        if self.parameter_mode is not None:
            body["parameter_mode"] = self.parameter_mode
        if self.parameter_type is not None:
            body["parameter_type"] = self.parameter_type
        if self.position is not None:
            body["position"] = self.position
        if self.type_interval_type is not None:
            body["type_interval_type"] = self.type_interval_type
        if self.type_json is not None:
            body["type_json"] = self.type_json
        if self.type_name is not None:
            body["type_name"] = self.type_name
        if self.type_precision is not None:
            body["type_precision"] = self.type_precision
        if self.type_scale is not None:
            body["type_scale"] = self.type_scale
        if self.type_text is not None:
            body["type_text"] = self.type_text
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionParameterInfo:
        """Deserializes the FunctionParameterInfo from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            name=d.get("name", None),
            parameter_default=d.get("parameter_default", None),
            parameter_mode=_enum(d, "parameter_mode", FunctionParameterMode),
            parameter_type=_enum(d, "parameter_type", FunctionParameterType),
            position=d.get("position", None),
            type_interval_type=d.get("type_interval_type", None),
            type_json=d.get("type_json", None),
            type_name=_enum(d, "type_name", ColumnTypeName),
            type_precision=d.get("type_precision", None),
            type_scale=d.get("type_scale", None),
            type_text=d.get("type_text", None),
        )


@dataclass
class FunctionParameterInfos:
    parameters: Optional[List[FunctionParameterInfo]] = None
    """The parameters that make up the list, ordered by position."""

    def as_dict(self) -> dict:
        """Serializes the FunctionParameterInfos into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.parameters:
            body["parameters"] = [v.as_dict() for v in self.parameters]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the FunctionParameterInfos into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.parameters:
            body["parameters"] = self.parameters
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> FunctionParameterInfos:
        """Deserializes the FunctionParameterInfos from a dictionary."""
        return cls(parameters=_repeated_dict(d, "parameters", FunctionParameterInfo))


class FunctionParameterMode(Enum):
    IN = "IN"


class FunctionParameterType(Enum):
    COLUMN = "COLUMN"
    PARAM = "PARAM"


@dataclass
class GcpOauthToken:
    """GCP temporary credentials for API authentication. Read more at
    https://developers.google.com/identity/protocols/oauth2/service-account"""

    oauth_token: Optional[str] = None
    """The OAuth 2.0 access token to pass as a bearer token to Google Cloud APIs."""

    def as_dict(self) -> dict:
        """Serializes the GcpOauthToken into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.oauth_token is not None:
            body["oauth_token"] = self.oauth_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GcpOauthToken into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.oauth_token is not None:
            body["oauth_token"] = self.oauth_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GcpOauthToken:
        """Deserializes the GcpOauthToken from a dictionary."""
        return cls(oauth_token=d.get("oauth_token", None))


@dataclass
class GcpPubsub:
    managed_resource_id: Optional[str] = None
    """Unique identifier included in the name of file events managed cloud resources."""

    subscription_name: Optional[str] = None
    """The Pub/Sub subscription name in the format ``projects/{project}/subscriptions/{subscription
    name}``. Only required for provided_pubsub."""

    def as_dict(self) -> dict:
        """Serializes the GcpPubsub into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.subscription_name is not None:
            body["subscription_name"] = self.subscription_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GcpPubsub into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.managed_resource_id is not None:
            body["managed_resource_id"] = self.managed_resource_id
        if self.subscription_name is not None:
            body["subscription_name"] = self.subscription_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GcpPubsub:
        """Deserializes the GcpPubsub from a dictionary."""
        return cls(
            managed_resource_id=d.get("managed_resource_id", None), subscription_name=d.get("subscription_name", None)
        )


@dataclass
class GenerateTemporaryPathCredentialResponse:
    aws_temp_credentials: Optional[AwsCredentials] = None
    """Temporary AWS credentials that can be used to sign AWS API requests."""

    azure_aad: Optional[AzureActiveDirectoryToken] = None
    """A Microsoft Entra ID (formerly Azure Active Directory) token that is issued for the credential's
    identity."""

    azure_user_delegation_sas: Optional[AzureUserDelegationSas] = None
    """An Azure user delegation shared access signature (SAS) that grants access to the requested
    storage path."""

    expiration_time: Optional[int] = None
    """Server time when the credential will expire, in epoch milliseconds. The API client is advised to
    cache the credential given this expiration time."""

    gcp_oauth_token: Optional[GcpOauthToken] = None
    """A GCP OAuth 2.0 access token that is issued for the credential's service account."""

    r2_temp_credentials: Optional[R2Credentials] = None
    """Temporary Cloudflare R2 credentials that can be used with the R2 S3-compatible API."""

    url: Optional[str] = None
    """The URL of the storage path accessible by the temporary credential."""

    def as_dict(self) -> dict:
        """Serializes the GenerateTemporaryPathCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials.as_dict()
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad.as_dict()
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas.as_dict()
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token.as_dict()
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenerateTemporaryPathCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenerateTemporaryPathCredentialResponse:
        """Deserializes the GenerateTemporaryPathCredentialResponse from a dictionary."""
        return cls(
            aws_temp_credentials=_from_dict(d, "aws_temp_credentials", AwsCredentials),
            azure_aad=_from_dict(d, "azure_aad", AzureActiveDirectoryToken),
            azure_user_delegation_sas=_from_dict(d, "azure_user_delegation_sas", AzureUserDelegationSas),
            expiration_time=_int64(d, "expiration_time"),
            gcp_oauth_token=_from_dict(d, "gcp_oauth_token", GcpOauthToken),
            r2_temp_credentials=_from_dict(d, "r2_temp_credentials", R2Credentials),
            url=d.get("url", None),
        )


@dataclass
class GenerateTemporaryServiceCredentialAzureOptions:
    """The Azure cloud options to customize the requested temporary credential"""

    resources: Optional[List[str]] = None
    """The resources to which the temporary Azure credential should apply. These resources are the
    scopes that are passed to the token provider (see
    https://learn.microsoft.com/python/api/azure-core/azure.core.credentials.tokencredential?view=azure-python).
    Exactly one resource is supported, and its URL must end with the ``.default`` scope."""

    def as_dict(self) -> dict:
        """Serializes the GenerateTemporaryServiceCredentialAzureOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.resources:
            body["resources"] = [v for v in self.resources]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenerateTemporaryServiceCredentialAzureOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.resources:
            body["resources"] = self.resources
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenerateTemporaryServiceCredentialAzureOptions:
        """Deserializes the GenerateTemporaryServiceCredentialAzureOptions from a dictionary."""
        return cls(resources=d.get("resources", None))


@dataclass
class GenerateTemporaryServiceCredentialGcpOptions:
    """The GCP cloud options to customize the requested temporary credential"""

    scopes: Optional[List[str]] = None
    """The scopes to which the temporary GCP credential should apply. These resources are the scopes
    that are passed to the token provider (see
    https://google-auth.readthedocs.io/en/latest/reference/google.auth.html#google.auth.credentials.Credentials).
    Each scope must be a Google OAuth 2.0 scope URL on the ``googleapis.com`` or
    ``www.googleapis.com`` host."""

    def as_dict(self) -> dict:
        """Serializes the GenerateTemporaryServiceCredentialGcpOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.scopes:
            body["scopes"] = [v for v in self.scopes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenerateTemporaryServiceCredentialGcpOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.scopes:
            body["scopes"] = self.scopes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenerateTemporaryServiceCredentialGcpOptions:
        """Deserializes the GenerateTemporaryServiceCredentialGcpOptions from a dictionary."""
        return cls(scopes=d.get("scopes", None))


@dataclass
class GenerateTemporaryTableCredentialResponse:
    aws_temp_credentials: Optional[AwsCredentials] = None
    """Temporary AWS credentials that can be used to sign AWS API requests."""

    azure_aad: Optional[AzureActiveDirectoryToken] = None
    """A Microsoft Entra ID (formerly Azure Active Directory) token that is issued for the credential's
    identity."""

    azure_user_delegation_sas: Optional[AzureUserDelegationSas] = None
    """An Azure user delegation shared access signature (SAS) that grants access to the requested
    storage path."""

    expiration_time: Optional[int] = None
    """Server time when the credential will expire, in epoch milliseconds. The API client is advised to
    cache the credential given this expiration time."""

    gcp_oauth_token: Optional[GcpOauthToken] = None
    """A GCP OAuth 2.0 access token that is issued for the credential's service account."""

    r2_temp_credentials: Optional[R2Credentials] = None
    """Temporary Cloudflare R2 credentials that can be used with the R2 S3-compatible API."""

    url: Optional[str] = None
    """The URL of the storage path accessible by the temporary credential."""

    def as_dict(self) -> dict:
        """Serializes the GenerateTemporaryTableCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials.as_dict()
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad.as_dict()
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas.as_dict()
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token.as_dict()
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenerateTemporaryTableCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenerateTemporaryTableCredentialResponse:
        """Deserializes the GenerateTemporaryTableCredentialResponse from a dictionary."""
        return cls(
            aws_temp_credentials=_from_dict(d, "aws_temp_credentials", AwsCredentials),
            azure_aad=_from_dict(d, "azure_aad", AzureActiveDirectoryToken),
            azure_user_delegation_sas=_from_dict(d, "azure_user_delegation_sas", AzureUserDelegationSas),
            expiration_time=_int64(d, "expiration_time"),
            gcp_oauth_token=_from_dict(d, "gcp_oauth_token", GcpOauthToken),
            r2_temp_credentials=_from_dict(d, "r2_temp_credentials", R2Credentials),
            url=d.get("url", None),
        )


@dataclass
class GenerateTemporaryVolumeCredentialResponse:
    aws_temp_credentials: Optional[AwsCredentials] = None
    """Temporary AWS credentials that can be used to sign AWS API requests."""

    azure_aad: Optional[AzureActiveDirectoryToken] = None
    """A Microsoft Entra ID (formerly Azure Active Directory) token that is issued for the credential's
    identity."""

    azure_user_delegation_sas: Optional[AzureUserDelegationSas] = None
    """An Azure user delegation shared access signature (SAS) that grants access to the requested
    storage path."""

    expiration_time: Optional[int] = None
    """Server time when the credential will expire, in epoch milliseconds. The API client is advised to
    cache the credential given this expiration time."""

    gcp_oauth_token: Optional[GcpOauthToken] = None
    """A GCP OAuth 2.0 access token that is issued for the credential's service account."""

    r2_temp_credentials: Optional[R2Credentials] = None
    """Temporary Cloudflare R2 credentials that can be used with the R2 S3-compatible API."""

    url: Optional[str] = None
    """The URL of the storage path accessible by the temporary credential."""

    def as_dict(self) -> dict:
        """Serializes the GenerateTemporaryVolumeCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials.as_dict()
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad.as_dict()
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas.as_dict()
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token.as_dict()
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials.as_dict()
        if self.url is not None:
            body["url"] = self.url
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GenerateTemporaryVolumeCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad
        if self.azure_user_delegation_sas:
            body["azure_user_delegation_sas"] = self.azure_user_delegation_sas
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials
        if self.url is not None:
            body["url"] = self.url
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GenerateTemporaryVolumeCredentialResponse:
        """Deserializes the GenerateTemporaryVolumeCredentialResponse from a dictionary."""
        return cls(
            aws_temp_credentials=_from_dict(d, "aws_temp_credentials", AwsCredentials),
            azure_aad=_from_dict(d, "azure_aad", AzureActiveDirectoryToken),
            azure_user_delegation_sas=_from_dict(d, "azure_user_delegation_sas", AzureUserDelegationSas),
            expiration_time=_int64(d, "expiration_time"),
            gcp_oauth_token=_from_dict(d, "gcp_oauth_token", GcpOauthToken),
            r2_temp_credentials=_from_dict(d, "r2_temp_credentials", R2Credentials),
            url=d.get("url", None),
        )


@dataclass
class GetCatalogWorkspaceBindingsResponse:
    workspaces: Optional[List[int]] = None
    """The IDs of the workspaces that are bound to the catalog."""

    def as_dict(self) -> dict:
        """Serializes the GetCatalogWorkspaceBindingsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.workspaces:
            body["workspaces"] = [v for v in self.workspaces]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetCatalogWorkspaceBindingsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.workspaces:
            body["workspaces"] = self.workspaces
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetCatalogWorkspaceBindingsResponse:
        """Deserializes the GetCatalogWorkspaceBindingsResponse from a dictionary."""
        return cls(workspaces=_repeated_int64(d, "workspaces"))


@dataclass
class GetMetastoreSummaryResponse:
    cloud: Optional[str] = None
    """Cloud vendor of the metastore home shard (e.g., ``aws``, ``azure``, ``gcp``)."""

    created_at: Optional[int] = None
    """Time at which this metastore was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of metastore creator."""

    default_data_access_config_id: Optional[str] = None
    """Unique identifier of the metastore's (Default) Data Access Configuration."""

    delta_sharing_organization_name: Optional[str] = None
    """The organization name of a Delta Sharing entity, to be used in Databricks-to-Databricks Delta
    Sharing as the official name."""

    delta_sharing_recipient_token_lifetime_in_seconds: Optional[int] = None
    """The lifetime of delta sharing recipient token in seconds."""

    delta_sharing_scope: Optional[DeltaSharingScopeEnum] = None
    """The scope of Delta Sharing enabled for the metastore."""

    external_access_enabled: Optional[bool] = None
    """Whether to allow non-DBR clients to directly access entities under the metastore."""

    global_metastore_id: Optional[str] = None
    """Globally unique metastore ID across clouds and regions, of the form
    ``cloud:region:metastore_id``."""

    metastore_id: Optional[str] = None
    """Unique identifier of metastore."""

    name: Optional[str] = None
    """The user-specified name of the metastore."""

    owner: Optional[str] = None
    """The owner of the metastore."""

    privilege_model_version: Optional[str] = None
    """Privilege model version of the metastore, of the form ``major.minor`` (e.g., ``1.0``)."""

    region: Optional[str] = None
    """Cloud region which the metastore serves (e.g., ``us-west-2``, ``westus``)."""

    storage_root: Optional[str] = None
    """The storage root URL for metastore"""

    storage_root_credential_id: Optional[str] = None
    """UUID of storage credential to access the metastore storage_root."""

    storage_root_credential_name: Optional[str] = None
    """Name of the storage credential to access the metastore storage_root."""

    updated_at: Optional[int] = None
    """Time at which the metastore was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the metastore."""

    def as_dict(self) -> dict:
        """Serializes the GetMetastoreSummaryResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.default_data_access_config_id is not None:
            body["default_data_access_config_id"] = self.default_data_access_config_id
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope.value
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.global_metastore_id is not None:
            body["global_metastore_id"] = self.global_metastore_id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        if self.storage_root_credential_name is not None:
            body["storage_root_credential_name"] = self.storage_root_credential_name
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetMetastoreSummaryResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.default_data_access_config_id is not None:
            body["default_data_access_config_id"] = self.default_data_access_config_id
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.global_metastore_id is not None:
            body["global_metastore_id"] = self.global_metastore_id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        if self.storage_root_credential_name is not None:
            body["storage_root_credential_name"] = self.storage_root_credential_name
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetMetastoreSummaryResponse:
        """Deserializes the GetMetastoreSummaryResponse from a dictionary."""
        return cls(
            cloud=d.get("cloud", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            default_data_access_config_id=d.get("default_data_access_config_id", None),
            delta_sharing_organization_name=d.get("delta_sharing_organization_name", None),
            delta_sharing_recipient_token_lifetime_in_seconds=_int64(
                d, "delta_sharing_recipient_token_lifetime_in_seconds"
            ),
            delta_sharing_scope=_enum(d, "delta_sharing_scope", DeltaSharingScopeEnum),
            external_access_enabled=d.get("external_access_enabled", None),
            global_metastore_id=d.get("global_metastore_id", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            privilege_model_version=d.get("privilege_model_version", None),
            region=d.get("region", None),
            storage_root=d.get("storage_root", None),
            storage_root_credential_id=d.get("storage_root_credential_id", None),
            storage_root_credential_name=d.get("storage_root_credential_name", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class GetPermissionsResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    privilege_assignments: Optional[List[PrivilegeAssignment]] = None
    """The privileges assigned to each principal"""

    def as_dict(self) -> dict:
        """Serializes the GetPermissionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = [v.as_dict() for v in self.privilege_assignments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetPermissionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = self.privilege_assignments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetPermissionsResponse:
        """Deserializes the GetPermissionsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            privilege_assignments=_repeated_dict(d, "privilege_assignments", PrivilegeAssignment),
        )


@dataclass
class GetQuotaResponse:
    quota_info: Optional[QuotaInfo] = None
    """The returned QuotaInfo."""

    def as_dict(self) -> dict:
        """Serializes the GetQuotaResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.quota_info:
            body["quota_info"] = self.quota_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetQuotaResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.quota_info:
            body["quota_info"] = self.quota_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetQuotaResponse:
        """Deserializes the GetQuotaResponse from a dictionary."""
        return cls(quota_info=_from_dict(d, "quota_info", QuotaInfo))


@dataclass
class GetWorkspaceBindingsResponse:
    bindings: Optional[List[WorkspaceBinding]] = None
    """List of workspace bindings"""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the GetWorkspaceBindingsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bindings:
            body["bindings"] = [v.as_dict() for v in self.bindings]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GetWorkspaceBindingsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bindings:
            body["bindings"] = self.bindings
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GetWorkspaceBindingsResponse:
        """Deserializes the GetWorkspaceBindingsResponse from a dictionary."""
        return cls(
            bindings=_repeated_dict(d, "bindings", WorkspaceBinding), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class GovernedTagReference:
    """A governed tag referenced by a policy condition."""

    tag_key: str
    """The governed tag key."""

    tag_value: Optional[str] = None
    """The governed tag value, when the policy references a specific value."""

    def as_dict(self) -> dict:
        """Serializes the GovernedTagReference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        if self.tag_value is not None:
            body["tag_value"] = self.tag_value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GovernedTagReference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        if self.tag_value is not None:
            body["tag_value"] = self.tag_value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GovernedTagReference:
        """Deserializes the GovernedTagReference from a dictionary."""
        return cls(tag_key=d.get("tag_key", None), tag_value=d.get("tag_value", None))


@dataclass
class GrantOptions:
    privileges: List[str]
    """List of privileges to grant. When any of these privileges are requested, the policy will grant
    access if the principal and condition match. Required on create and update."""

    def as_dict(self) -> dict:
        """Serializes the GrantOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.privileges:
            body["privileges"] = [v for v in self.privileges]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the GrantOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.privileges:
            body["privileges"] = self.privileges
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> GrantOptions:
        """Deserializes the GrantOptions from a dictionary."""
        return cls(privileges=d.get("privileges", None))


@dataclass
class InferenceTableConfig:
    """Configuration for logging request and response payloads to a Unity Catalog inference table. When
    this configuration is present, payload logging is enabled by default."""

    parent: str
    """Parent Unity Catalog schema where the inference table is created, in the form
    ``schemas/{catalog}.{schema}``. Required when configuring an inference table. After the
    inference table is created, this field cannot be changed."""

    disabled: Optional[bool] = None
    """Whether payload logging is disabled. Logging is enabled by default. Set this to ``true`` to
    pause logging without deleting the inference table or its configuration. ``parent`` remains
    required when logging is disabled."""

    is_deleted: Optional[bool] = None
    """Whether the referenced inference table has been deleted. The configuration remains visible so
    you can identify the broken dependency. Payload logging cannot continue until the table is
    restored or the configuration is updated."""

    table: Optional[str] = None
    """Resource name of the Unity Catalog table that receives the payload logs. Format:
    ``tables/{catalog}.{schema}.{table}``."""

    table_name_prefix: Optional[str] = None
    """Prefix used to form the inference table's registered name. AI Gateway appends ``_payload``; for
    example, ``table_name_prefix = "orders"`` creates ``orders_payload``. If unset, the prefix
    defaults to the service name. Read ``table`` from the response for the resulting resource name.
    After the inference table is created, this field cannot be changed."""

    def as_dict(self) -> dict:
        """Serializes the InferenceTableConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.disabled is not None:
            body["disabled"] = self.disabled
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.parent is not None:
            body["parent"] = self.parent
        if self.table is not None:
            body["table"] = self.table
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the InferenceTableConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.disabled is not None:
            body["disabled"] = self.disabled
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.parent is not None:
            body["parent"] = self.parent
        if self.table is not None:
            body["table"] = self.table
        if self.table_name_prefix is not None:
            body["table_name_prefix"] = self.table_name_prefix
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> InferenceTableConfig:
        """Deserializes the InferenceTableConfig from a dictionary."""
        return cls(
            disabled=d.get("disabled", None),
            is_deleted=d.get("is_deleted", None),
            parent=d.get("parent", None),
            table=d.get("table", None),
            table_name_prefix=d.get("table_name_prefix", None),
        )


class IsolationMode(Enum):
    ISOLATION_MODE_ISOLATED = "ISOLATION_MODE_ISOLATED"
    ISOLATION_MODE_OPEN = "ISOLATION_MODE_OPEN"


class LineageDirection(Enum):
    DOWNSTREAM = "DOWNSTREAM"
    UPSTREAM = "UPSTREAM"


@dataclass
class ListAccountMetastoreAssignmentsResponse:
    """The metastore assignments were successfully returned."""

    workspace_ids: Optional[List[int]] = None

    def as_dict(self) -> dict:
        """Serializes the ListAccountMetastoreAssignmentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.workspace_ids:
            body["workspace_ids"] = [v for v in self.workspace_ids]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListAccountMetastoreAssignmentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.workspace_ids:
            body["workspace_ids"] = self.workspace_ids
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListAccountMetastoreAssignmentsResponse:
        """Deserializes the ListAccountMetastoreAssignmentsResponse from a dictionary."""
        return cls(workspace_ids=_repeated_int64(d, "workspace_ids"))


@dataclass
class ListAccountStorageCredentialsResponse:
    """The metastore storage credentials were successfully returned."""

    storage_credentials: Optional[List[StorageCredentialInfo]] = None
    """An array of metastore storage credentials."""

    def as_dict(self) -> dict:
        """Serializes the ListAccountStorageCredentialsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.storage_credentials:
            body["storage_credentials"] = [v.as_dict() for v in self.storage_credentials]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListAccountStorageCredentialsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.storage_credentials:
            body["storage_credentials"] = self.storage_credentials
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListAccountStorageCredentialsResponse:
        """Deserializes the ListAccountStorageCredentialsResponse from a dictionary."""
        return cls(storage_credentials=_repeated_dict(d, "storage_credentials", StorageCredentialInfo))


@dataclass
class ListCatalogsResponse:
    catalogs: Optional[List[CatalogInfo]] = None
    """An array of catalog information objects."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListCatalogsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalogs:
            body["catalogs"] = [v.as_dict() for v in self.catalogs]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListCatalogsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalogs:
            body["catalogs"] = self.catalogs
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListCatalogsResponse:
        """Deserializes the ListCatalogsResponse from a dictionary."""
        return cls(catalogs=_repeated_dict(d, "catalogs", CatalogInfo), next_page_token=d.get("next_page_token", None))


@dataclass
class ListConnectionsResponse:
    connections: Optional[List[ConnectionInfo]] = None
    """An array of connection information objects."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListConnectionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.connections:
            body["connections"] = [v.as_dict() for v in self.connections]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListConnectionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.connections:
            body["connections"] = self.connections
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListConnectionsResponse:
        """Deserializes the ListConnectionsResponse from a dictionary."""
        return cls(
            connections=_repeated_dict(d, "connections", ConnectionInfo), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListCredentialsResponse:
    credentials: Optional[List[CredentialInfo]] = None

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListCredentialsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.credentials:
            body["credentials"] = [v.as_dict() for v in self.credentials]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListCredentialsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.credentials:
            body["credentials"] = self.credentials
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListCredentialsResponse:
        """Deserializes the ListCredentialsResponse from a dictionary."""
        return cls(
            credentials=_repeated_dict(d, "credentials", CredentialInfo), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListEffectivePrivilegeAssignmentsResponse:
    effective_privilege_assignments: Optional[List[EffectivePrivilegeAssignment]] = None
    """The effective privilege assignments for the securable (and optional principal)."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListEffectivePrivilegeAssignmentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.effective_privilege_assignments:
            body["effective_privilege_assignments"] = [v.as_dict() for v in self.effective_privilege_assignments]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListEffectivePrivilegeAssignmentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.effective_privilege_assignments:
            body["effective_privilege_assignments"] = self.effective_privilege_assignments
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListEffectivePrivilegeAssignmentsResponse:
        """Deserializes the ListEffectivePrivilegeAssignmentsResponse from a dictionary."""
        return cls(
            effective_privilege_assignments=_repeated_dict(
                d, "effective_privilege_assignments", EffectivePrivilegeAssignment
            ),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListEntityTagAssignmentsResponse:
    next_page_token: Optional[str] = None
    """Optional. Pagination token for retrieving the next page of results"""

    tag_assignments: Optional[List[EntityTagAssignment]] = None
    """The list of tag assignments"""

    def as_dict(self) -> dict:
        """Serializes the ListEntityTagAssignmentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tag_assignments:
            body["tag_assignments"] = [v.as_dict() for v in self.tag_assignments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListEntityTagAssignmentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tag_assignments:
            body["tag_assignments"] = self.tag_assignments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListEntityTagAssignmentsResponse:
        """Deserializes the ListEntityTagAssignmentsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            tag_assignments=_repeated_dict(d, "tag_assignments", EntityTagAssignment),
        )


@dataclass
class ListExternalLineageRelationshipsResponse:
    external_lineage_relationships: Optional[List[ExternalLineageInfo]] = None
    """Relationships that match the query. Each entry describes the object at the other end of the
    relationship in one of ``table_info``, ``file_info``, ``model_info``, or
    ``external_metadata_info``, together with the relationship itself in ``external_lineage_info``."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Omitted when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListExternalLineageRelationshipsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_lineage_relationships:
            body["external_lineage_relationships"] = [v.as_dict() for v in self.external_lineage_relationships]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListExternalLineageRelationshipsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_lineage_relationships:
            body["external_lineage_relationships"] = self.external_lineage_relationships
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListExternalLineageRelationshipsResponse:
        """Deserializes the ListExternalLineageRelationshipsResponse from a dictionary."""
        return cls(
            external_lineage_relationships=_repeated_dict(d, "external_lineage_relationships", ExternalLineageInfo),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListExternalLocationsResponse:
    external_locations: Optional[List[ExternalLocationInfo]] = None
    """An array of external locations."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListExternalLocationsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_locations:
            body["external_locations"] = [v.as_dict() for v in self.external_locations]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListExternalLocationsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_locations:
            body["external_locations"] = self.external_locations
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListExternalLocationsResponse:
        """Deserializes the ListExternalLocationsResponse from a dictionary."""
        return cls(
            external_locations=_repeated_dict(d, "external_locations", ExternalLocationInfo),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListExternalMetadataResponse:
    external_metadata: Optional[List[ExternalMetadata]] = None

    next_page_token: Optional[str] = None

    def as_dict(self) -> dict:
        """Serializes the ListExternalMetadataResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.external_metadata:
            body["external_metadata"] = [v.as_dict() for v in self.external_metadata]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListExternalMetadataResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.external_metadata:
            body["external_metadata"] = self.external_metadata
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListExternalMetadataResponse:
        """Deserializes the ListExternalMetadataResponse from a dictionary."""
        return cls(
            external_metadata=_repeated_dict(d, "external_metadata", ExternalMetadata),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListFunctionsResponse:
    functions: Optional[List[FunctionInfo]] = None
    """An array of function information objects."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListFunctionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.functions:
            body["functions"] = [v.as_dict() for v in self.functions]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListFunctionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.functions:
            body["functions"] = self.functions
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListFunctionsResponse:
        """Deserializes the ListFunctionsResponse from a dictionary."""
        return cls(
            functions=_repeated_dict(d, "functions", FunctionInfo), next_page_token=d.get("next_page_token", None)
        )


class ListMcpServicesRequestView(Enum):
    """Controls which fields are populated on each McpService in the response. The server uses
    ``BASIC`` when ``view`` is unset. Callers needing the full configuration must request it
    explicitly with ``view = FULL``."""

    BASIC = "BASIC"
    FULL = "FULL"


@dataclass
class ListMcpServicesResponse:
    """Response for listing MCP services."""

    mcp_services: Optional[List[McpService]] = None
    """The list of MCP services."""

    next_page_token: Optional[str] = None
    """Pagination token for retrieving the next page. Empty when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListMcpServicesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.mcp_services:
            body["mcp_services"] = [v.as_dict() for v in self.mcp_services]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListMcpServicesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.mcp_services:
            body["mcp_services"] = self.mcp_services
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListMcpServicesResponse:
        """Deserializes the ListMcpServicesResponse from a dictionary."""
        return cls(
            mcp_services=_repeated_dict(d, "mcp_services", McpService), next_page_token=d.get("next_page_token", None)
        )


@dataclass
class ListMetastoresResponse:
    metastores: Optional[List[MetastoreInfo]] = None
    """An array of metastore information objects."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListMetastoresResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metastores:
            body["metastores"] = [v.as_dict() for v in self.metastores]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListMetastoresResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metastores:
            body["metastores"] = self.metastores
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListMetastoresResponse:
        """Deserializes the ListMetastoresResponse from a dictionary."""
        return cls(
            metastores=_repeated_dict(d, "metastores", MetastoreInfo), next_page_token=d.get("next_page_token", None)
        )


class ListModelProviderServicesRequestView(Enum):
    """Controls which fields are populated on each ModelProviderService in the response. The server
    uses ``BASIC`` when ``view`` is unset. Callers needing the full configuration must request it
    explicitly with ``view = FULL``."""

    BASIC = "BASIC"
    FULL = "FULL"


@dataclass
class ListModelProviderServicesResponse:
    """Response for listing model provider services."""

    model_provider_services: Optional[List[ModelProviderService]] = None
    """The list of model provider services."""

    next_page_token: Optional[str] = None
    """Pagination token for retrieving the next page. Empty when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListModelProviderServicesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_provider_services:
            body["model_provider_services"] = [v.as_dict() for v in self.model_provider_services]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListModelProviderServicesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_provider_services:
            body["model_provider_services"] = self.model_provider_services
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListModelProviderServicesResponse:
        """Deserializes the ListModelProviderServicesResponse from a dictionary."""
        return cls(
            model_provider_services=_repeated_dict(d, "model_provider_services", ModelProviderService),
            next_page_token=d.get("next_page_token", None),
        )


class ListModelServicesRequestView(Enum):
    """Controls which fields are populated on each ModelService in the response. The server uses
    ``BASIC`` when ``view`` is unset. Callers needing the full configuration must request it
    explicitly with ``view = FULL``."""

    BASIC = "BASIC"
    FULL = "FULL"


@dataclass
class ListModelServicesResponse:
    """Response for listing model services."""

    model_services: Optional[List[ModelService]] = None
    """The list of model services."""

    next_page_token: Optional[str] = None
    """Pagination token for retrieving the next page. Empty when there are no more results."""

    def as_dict(self) -> dict:
        """Serializes the ListModelServicesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_services:
            body["model_services"] = [v.as_dict() for v in self.model_services]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListModelServicesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_services:
            body["model_services"] = self.model_services
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListModelServicesResponse:
        """Deserializes the ListModelServicesResponse from a dictionary."""
        return cls(
            model_services=_repeated_dict(d, "model_services", ModelService),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListModelVersionsResponse:
    model_versions: Optional[List[ModelVersionInfo]] = None

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    def as_dict(self) -> dict:
        """Serializes the ListModelVersionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_versions:
            body["model_versions"] = [v.as_dict() for v in self.model_versions]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListModelVersionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_versions:
            body["model_versions"] = self.model_versions
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListModelVersionsResponse:
        """Deserializes the ListModelVersionsResponse from a dictionary."""
        return cls(
            model_versions=_repeated_dict(d, "model_versions", ModelVersionInfo),
            next_page_token=d.get("next_page_token", None),
        )


@dataclass
class ListPoliciesResponse:
    next_page_token: Optional[str] = None
    """Optional opaque token for continuing pagination. ``page_token`` should be set to this value for
    the next request to retrieve the next page of results."""

    policies: Optional[List[PolicyInfo]] = None
    """The list of retrieved policies."""

    def as_dict(self) -> dict:
        """Serializes the ListPoliciesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.policies:
            body["policies"] = [v.as_dict() for v in self.policies]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListPoliciesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.policies:
            body["policies"] = self.policies
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListPoliciesResponse:
        """Deserializes the ListPoliciesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), policies=_repeated_dict(d, "policies", PolicyInfo))


@dataclass
class ListPrivilegeAssignmentsResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    privilege_assignments: Optional[List[PrivilegeAssignment]] = None

    def as_dict(self) -> dict:
        """Serializes the ListPrivilegeAssignmentsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = [v.as_dict() for v in self.privilege_assignments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListPrivilegeAssignmentsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.privilege_assignments:
            body["privilege_assignments"] = self.privilege_assignments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListPrivilegeAssignmentsResponse:
        """Deserializes the ListPrivilegeAssignmentsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            privilege_assignments=_repeated_dict(d, "privilege_assignments", PrivilegeAssignment),
        )


@dataclass
class ListQuotasResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request."""

    quotas: Optional[List[QuotaInfo]] = None
    """An array of returned QuotaInfos."""

    def as_dict(self) -> dict:
        """Serializes the ListQuotasResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.quotas:
            body["quotas"] = [v.as_dict() for v in self.quotas]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListQuotasResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.quotas:
            body["quotas"] = self.quotas
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListQuotasResponse:
        """Deserializes the ListQuotasResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), quotas=_repeated_dict(d, "quotas", QuotaInfo))


@dataclass
class ListRegisteredModelsResponse:
    next_page_token: Optional[str] = None
    """Opaque token for pagination. Omitted if there are no more results. page_token should be set to
    this value for fetching the next page."""

    registered_models: Optional[List[RegisteredModelInfo]] = None

    def as_dict(self) -> dict:
        """Serializes the ListRegisteredModelsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = [v.as_dict() for v in self.registered_models]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListRegisteredModelsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.registered_models:
            body["registered_models"] = self.registered_models
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListRegisteredModelsResponse:
        """Deserializes the ListRegisteredModelsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            registered_models=_repeated_dict(d, "registered_models", RegisteredModelInfo),
        )


@dataclass
class ListSchemasResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    schemas: Optional[List[SchemaInfo]] = None
    """An array of schema information objects."""

    def as_dict(self) -> dict:
        """Serializes the ListSchemasResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schemas:
            body["schemas"] = [v.as_dict() for v in self.schemas]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSchemasResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schemas:
            body["schemas"] = self.schemas
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSchemasResponse:
        """Deserializes the ListSchemasResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), schemas=_repeated_dict(d, "schemas", SchemaInfo))


@dataclass
class ListSecretsResponse:
    """Response message for ListSecrets."""

    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request."""

    secrets: Optional[List[Secret]] = None
    """An array of secret objects."""

    def as_dict(self) -> dict:
        """Serializes the ListSecretsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.secrets:
            body["secrets"] = [v.as_dict() for v in self.secrets]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSecretsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.secrets:
            body["secrets"] = self.secrets
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSecretsResponse:
        """Deserializes the ListSecretsResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), secrets=_repeated_dict(d, "secrets", Secret))


@dataclass
class ListSkillsResponse:
    """Response for listing skills."""

    next_page_token: Optional[str] = None
    """Pagination token for retrieving the next page of results."""

    skills: Optional[List[Skill]] = None
    """The list of skills."""

    def as_dict(self) -> dict:
        """Serializes the ListSkillsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.skills:
            body["skills"] = [v.as_dict() for v in self.skills]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSkillsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.skills:
            body["skills"] = self.skills
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSkillsResponse:
        """Deserializes the ListSkillsResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), skills=_repeated_dict(d, "skills", Skill))


@dataclass
class ListStorageCredentialsResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    storage_credentials: Optional[List[StorageCredentialInfo]] = None

    def as_dict(self) -> dict:
        """Serializes the ListStorageCredentialsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.storage_credentials:
            body["storage_credentials"] = [v.as_dict() for v in self.storage_credentials]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListStorageCredentialsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.storage_credentials:
            body["storage_credentials"] = self.storage_credentials
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListStorageCredentialsResponse:
        """Deserializes the ListStorageCredentialsResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None),
            storage_credentials=_repeated_dict(d, "storage_credentials", StorageCredentialInfo),
        )


@dataclass
class ListSystemSchemasResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    schemas: Optional[List[SystemSchemaInfo]] = None
    """An array of system schema information objects."""

    def as_dict(self) -> dict:
        """Serializes the ListSystemSchemasResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schemas:
            body["schemas"] = [v.as_dict() for v in self.schemas]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListSystemSchemasResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.schemas:
            body["schemas"] = self.schemas
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListSystemSchemasResponse:
        """Deserializes the ListSystemSchemasResponse from a dictionary."""
        return cls(
            next_page_token=d.get("next_page_token", None), schemas=_repeated_dict(d, "schemas", SystemSchemaInfo)
        )


@dataclass
class ListTableSummariesResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    tables: Optional[List[TableSummary]] = None
    """List of table summaries."""

    def as_dict(self) -> dict:
        """Serializes the ListTableSummariesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tables:
            body["tables"] = [v.as_dict() for v in self.tables]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListTableSummariesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tables:
            body["tables"] = self.tables
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListTableSummariesResponse:
        """Deserializes the ListTableSummariesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), tables=_repeated_dict(d, "tables", TableSummary))


@dataclass
class ListTablesResponse:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request (for the next page of results)."""

    tables: Optional[List[TableInfo]] = None
    """An array of table information objects."""

    def as_dict(self) -> dict:
        """Serializes the ListTablesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tables:
            body["tables"] = [v.as_dict() for v in self.tables]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListTablesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.tables:
            body["tables"] = self.tables
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListTablesResponse:
        """Deserializes the ListTablesResponse from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), tables=_repeated_dict(d, "tables", TableInfo))


@dataclass
class ListVolumesResponseContent:
    next_page_token: Optional[str] = None
    """Opaque token to retrieve the next page of results. Absent if there are no more pages.
    **page_token** should be set to this value for the next request to retrieve the next page of
    results."""

    volumes: Optional[List[VolumeInfo]] = None

    def as_dict(self) -> dict:
        """Serializes the ListVolumesResponseContent into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.volumes:
            body["volumes"] = [v.as_dict() for v in self.volumes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListVolumesResponseContent into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        if self.volumes:
            body["volumes"] = self.volumes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListVolumesResponseContent:
        """Deserializes the ListVolumesResponseContent from a dictionary."""
        return cls(next_page_token=d.get("next_page_token", None), volumes=_repeated_dict(d, "volumes", VolumeInfo))


@dataclass
class MatchColumn:
    alias: Optional[str] = None
    """Optional alias of the matched column."""

    condition: Optional[str] = None
    """The condition expression used to match a table column."""

    def as_dict(self) -> dict:
        """Serializes the MatchColumn into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.alias is not None:
            body["alias"] = self.alias
        if self.condition is not None:
            body["condition"] = self.condition
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MatchColumn into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.alias is not None:
            body["alias"] = self.alias
        if self.condition is not None:
            body["condition"] = self.condition
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MatchColumn:
        """Deserializes the MatchColumn from a dictionary."""
        return cls(alias=d.get("alias", None), condition=d.get("condition", None))


class MatchType(Enum):
    """The artifact pattern matching type"""

    PREFIX_MATCH = "PREFIX_MATCH"


@dataclass
class McpService:
    """A Unity Catalog securable that registers an MCP server through a Unity Catalog connection and
    exposes its tools for discovery, authorization, and invocation."""

    comment: Optional[str] = None
    """User-provided description."""

    config: Optional[McpServiceConfig] = None
    """Connection, tool selectors, and rate limits. Required on Create. On Update, provide this field
    when ``update_mask`` contains ``config`` or one of its subpaths."""

    create_time: Optional[Timestamp] = None
    """Time the MCP service was created."""

    created_by: Optional[str] = None
    """Username or service principal application ID of the principal that created the MCP service."""

    effective_owner: Optional[str] = None
    """Username, group name, or service principal application ID of the MCP service owner."""

    etag: Optional[str] = None
    """Optimistic concurrency token returned on every read. To make an Update or Delete conditional,
    pass the last-read value in that request's ``etag`` field. In REST responses, this value is a
    base64 string; URL-encode it when setting the ``etag`` query parameter."""

    metastore_id: Optional[str] = None
    """Unique identifier of the metastore that contains the MCP service."""

    name: Optional[str] = None
    """Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``.
    Each ``{...}`` component is capped at 255 characters individually. The server derives the name
    on Create from ``parent`` and ``mcp_service_id``; it is required and immutable on Update, Get,
    and Delete."""

    update_time: Optional[Timestamp] = None
    """Time the MCP service was last modified."""

    updated_by: Optional[str] = None
    """Username or service principal application ID of the principal that last updated the MCP service."""

    def as_dict(self) -> dict:
        """Serializes the McpService into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the McpService into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> McpService:
        """Deserializes the McpService from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            config=_from_dict(d, "config", McpServiceConfig),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            effective_owner=d.get("effective_owner", None),
            etag=d.get("etag", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class McpServiceConfig:
    """Operational configuration for an MCP service. Groups the source reference, tool selectors, and
    rate limits -- the fields that configure how the MCP service behaves at invocation time."""

    include_tool_selectors: Optional[List[str]] = None
    """Tool names or prefix patterns to expose from the MCP server. Use exact tool names or prefix
    patterns such as ``read_*``. An empty list exposes all tools. At most 1,024 selectors are
    allowed, and each selector can contain at most 256 characters."""

    rate_limits: Optional[List[RateLimit]] = None
    """Rate limits for tool invocations. Supported scopes are user, group, service principal, the
    service as a whole, and each user by default. Request and token limits are supported. Empty when
    no rate limit is configured."""

    source_connection: Optional[McpServiceConfigSourceConnection] = None
    """Unity Catalog connection referencing the MCP server. Required on Create."""

    def as_dict(self) -> dict:
        """Serializes the McpServiceConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.include_tool_selectors:
            body["include_tool_selectors"] = [v for v in self.include_tool_selectors]
        if self.rate_limits:
            body["rate_limits"] = [v.as_dict() for v in self.rate_limits]
        if self.source_connection:
            body["source_connection"] = self.source_connection.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the McpServiceConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.include_tool_selectors:
            body["include_tool_selectors"] = self.include_tool_selectors
        if self.rate_limits:
            body["rate_limits"] = self.rate_limits
        if self.source_connection:
            body["source_connection"] = self.source_connection
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> McpServiceConfig:
        """Deserializes the McpServiceConfig from a dictionary."""
        return cls(
            include_tool_selectors=d.get("include_tool_selectors", None),
            rate_limits=_repeated_dict(d, "rate_limits", RateLimit),
            source_connection=_from_dict(d, "source_connection", McpServiceConfigSourceConnection),
        )


@dataclass
class McpServiceConfigSourceConnection:
    """Unity Catalog connection that points to the MCP server. On Create, provide ``name`` in the
    schema-scoped form ``connections/{catalog}.{schema}.{connection}``. On read, the service
    populates the resolved connection metadata. If the connection is deleted, its reference remains
    visible so you can identify the broken dependency."""

    name: str
    """Resource name of the Unity Catalog connection used to access the MCP server, in the form
    ``connections/{catalog}.{schema}.{connection}``."""

    is_deleted: Optional[bool] = None
    """Whether the referenced connection has been deleted. The MCP service keeps the reference so
    callers can identify the broken dependency; tool invocation fails until the source connection is
    updated."""

    options: Optional[Dict[str, str]] = None
    """Options needed to build the U2M authorize request, returned as a flat map. When set, it
    includes: ``authorization_endpoint`` (OAuth authorize URL), ``token_endpoint`` (token-exchange
    URL), ``oauth_scope`` (space-separated scopes to request), ``client_id`` (OAuth client id), and
    ``oauth_provider`` (the OAuth provider)."""

    def as_dict(self) -> dict:
        """Serializes the McpServiceConfigSourceConnection into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the McpServiceConfigSourceConnection into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.name is not None:
            body["name"] = self.name
        if self.options:
            body["options"] = self.options
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> McpServiceConfigSourceConnection:
        """Deserializes the McpServiceConfigSourceConnection from a dictionary."""
        return cls(is_deleted=d.get("is_deleted", None), name=d.get("name", None), options=d.get("options", None))


@dataclass
class McpServiceUserMappedCredential:
    """A caller's per-user OAuth credential for an MCP service."""

    options: Optional[Dict[str, str]] = None
    """Token-expiry info for the credential, returned as a flat map: ``access_token_expiration``
    (always set) and ``refresh_token_expiration`` (set when the credential has a refresh token).
    Both values are timestamps."""

    provisioning_info: Optional[ProvisioningInfo] = None
    """Provisioning state of the credential. ``ACTIVE`` means the caller is logged in and the
    credential is usable; any other state means the login has not completed."""

    def as_dict(self) -> dict:
        """Serializes the McpServiceUserMappedCredential into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.options:
            body["options"] = self.options
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the McpServiceUserMappedCredential into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.options:
            body["options"] = self.options
        if self.provisioning_info:
            body["provisioning_info"] = self.provisioning_info
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> McpServiceUserMappedCredential:
        """Deserializes the McpServiceUserMappedCredential from a dictionary."""
        return cls(
            options=d.get("options", None), provisioning_info=_from_dict(d, "provisioning_info", ProvisioningInfo)
        )


@dataclass
class McpServiceUserMappedCredentialLogin:
    """Login input for an MCP service user credential. Carries the OAuth exchange fields as a flat map."""

    options: Optional[Dict[str, str]] = None
    """OAuth exchange fields: ``pkce_verifier``, ``authorization_code``, and ``oauth_redirect_uri``."""

    def as_dict(self) -> dict:
        """Serializes the McpServiceUserMappedCredentialLogin into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.options:
            body["options"] = self.options
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the McpServiceUserMappedCredentialLogin into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.options:
            body["options"] = self.options
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> McpServiceUserMappedCredentialLogin:
        """Deserializes the McpServiceUserMappedCredentialLogin from a dictionary."""
        return cls(options=d.get("options", None))


@dataclass
class MetastoreAssignment:
    workspace_id: int
    """The unique ID of the Databricks workspace."""

    metastore_id: str
    """The unique ID of the metastore."""

    default_catalog_name: Optional[str] = None
    """The name of the default catalog in the metastore. This field is deprecated. Please use "Default
    Namespace API" to configure the default catalog for a Databricks workspace."""

    def as_dict(self) -> dict:
        """Serializes the MetastoreAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MetastoreAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MetastoreAssignment:
        """Deserializes the MetastoreAssignment from a dictionary."""
        return cls(
            default_catalog_name=d.get("default_catalog_name", None),
            metastore_id=d.get("metastore_id", None),
            workspace_id=_int64(d, "workspace_id"),
        )


@dataclass
class MetastoreInfo:
    cloud: Optional[str] = None
    """Cloud vendor of the metastore home shard (e.g., ``aws``, ``azure``, ``gcp``)."""

    created_at: Optional[int] = None
    """Time at which this metastore was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of metastore creator."""

    default_data_access_config_id: Optional[str] = None
    """Unique identifier of the metastore's (Default) Data Access Configuration."""

    delta_sharing_organization_name: Optional[str] = None
    """The organization name of a Delta Sharing entity, to be used in Databricks-to-Databricks Delta
    Sharing as the official name."""

    delta_sharing_recipient_token_lifetime_in_seconds: Optional[int] = None
    """The lifetime of delta sharing recipient token in seconds."""

    delta_sharing_scope: Optional[DeltaSharingScopeEnum] = None
    """The scope of Delta Sharing enabled for the metastore."""

    external_access_enabled: Optional[bool] = None
    """Whether to allow non-DBR clients to directly access entities under the metastore."""

    global_metastore_id: Optional[str] = None
    """Globally unique metastore ID across clouds and regions, of the form
    ``cloud:region:metastore_id``."""

    metastore_id: Optional[str] = None
    """Unique identifier of metastore."""

    name: Optional[str] = None
    """The user-specified name of the metastore."""

    owner: Optional[str] = None
    """The owner of the metastore."""

    privilege_model_version: Optional[str] = None
    """Privilege model version of the metastore, of the form ``major.minor`` (e.g., ``1.0``)."""

    region: Optional[str] = None
    """Cloud region which the metastore serves (e.g., ``us-west-2``, ``westus``)."""

    storage_root: Optional[str] = None
    """The storage root URL for metastore"""

    storage_root_credential_id: Optional[str] = None
    """UUID of storage credential to access the metastore storage_root."""

    storage_root_credential_name: Optional[str] = None
    """Name of the storage credential to access the metastore storage_root."""

    updated_at: Optional[int] = None
    """Time at which the metastore was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the metastore."""

    def as_dict(self) -> dict:
        """Serializes the MetastoreInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.default_data_access_config_id is not None:
            body["default_data_access_config_id"] = self.default_data_access_config_id
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope.value
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.global_metastore_id is not None:
            body["global_metastore_id"] = self.global_metastore_id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        if self.storage_root_credential_name is not None:
            body["storage_root_credential_name"] = self.storage_root_credential_name
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MetastoreInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.cloud is not None:
            body["cloud"] = self.cloud
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.default_data_access_config_id is not None:
            body["default_data_access_config_id"] = self.default_data_access_config_id
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.global_metastore_id is not None:
            body["global_metastore_id"] = self.global_metastore_id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.region is not None:
            body["region"] = self.region
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        if self.storage_root_credential_name is not None:
            body["storage_root_credential_name"] = self.storage_root_credential_name
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MetastoreInfo:
        """Deserializes the MetastoreInfo from a dictionary."""
        return cls(
            cloud=d.get("cloud", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            default_data_access_config_id=d.get("default_data_access_config_id", None),
            delta_sharing_organization_name=d.get("delta_sharing_organization_name", None),
            delta_sharing_recipient_token_lifetime_in_seconds=_int64(
                d, "delta_sharing_recipient_token_lifetime_in_seconds"
            ),
            delta_sharing_scope=_enum(d, "delta_sharing_scope", DeltaSharingScopeEnum),
            external_access_enabled=d.get("external_access_enabled", None),
            global_metastore_id=d.get("global_metastore_id", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            privilege_model_version=d.get("privilege_model_version", None),
            region=d.get("region", None),
            storage_root=d.get("storage_root", None),
            storage_root_credential_id=d.get("storage_root_credential_id", None),
            storage_root_credential_name=d.get("storage_root_credential_name", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class ModelProviderService:
    """A Unity Catalog securable that stores authentication and request configuration for an external
    model provider, such as OpenAI, Azure OpenAI, or Amazon Bedrock. Model service destinations
    reference it to send requests to that provider.

    A model provider service can be referenced by multiple model services. A model service can route
    across multiple model provider services for traffic splitting or failover."""

    comment: Optional[str] = None
    """User-provided description."""

    config: Optional[ModelProviderServiceConfig] = None
    """Provider authentication, exposed models, request-forwarding controls, rate limits, and payload
    logging. Required on Create. On Update, it is required only when ``config`` or one of its
    subpaths appears in ``update_mask``."""

    create_time: Optional[Timestamp] = None
    """Time the provider service was created."""

    created_by: Optional[str] = None
    """Username of the user who created the model provider service."""

    effective_owner: Optional[str] = None
    """Username or group name of the model provider service owner."""

    etag: Optional[str] = None
    """Optimistic concurrency token returned on every read. To make an Update or Delete conditional,
    pass the last-read value in that request's ``etag`` field. In REST responses, this value is a
    base64 string; URL-encode it when setting the ``etag`` query parameter."""

    metastore_id: Optional[str] = None
    """Unique identifier of the metastore that contains the model provider service."""

    name: Optional[str] = None
    """Resource name of the provider service. Format:
    ``model-provider-services/{catalog}.{schema}.{model_provider_service}``. Each ``{...}``
    component is capped at 255 characters individually. The server derives the name on Create from
    ``parent`` and ``model_provider_service_id``; it is required and immutable on Update, Get, and
    Delete."""

    update_time: Optional[Timestamp] = None
    """Time the provider service was last modified."""

    updated_by: Optional[str] = None
    """Username of the user who last updated the model provider service."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderService into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderService into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderService:
        """Deserializes the ModelProviderService from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            config=_from_dict(d, "config", ModelProviderServiceConfig),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            effective_owner=d.get("effective_owner", None),
            etag=d.get("etag", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class ModelProviderServiceConfig:
    """Behavioral configuration for a ModelProviderService: provider authentication and
    provider-specific fields, the catalog of models this provider service can route to, and the
    passthrough policy that governs how request headers, query parameters, and unmanaged subpaths
    cross the trust boundary to the upstream provider."""

    allow_all_targets: Optional[bool] = None
    """When true, allows models from the provider's built-in model catalog in addition to explicit
    ``targets``. When false, only models listed in ``targets`` are routable. Defaults to false.
    CUSTOM providers have no built-in model catalog and must leave this false and list their models
    in ``targets``."""

    amazon_bedrock: Optional[ModelProviderServiceConfigAmazonBedrockProviderConfig] = None
    """Configuration for Amazon Bedrock. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_AMAZON_BEDROCK``."""

    anthropic: Optional[ModelProviderServiceConfigAnthropicProviderConfig] = None
    """Configuration for Anthropic. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_ANTHROPIC``."""

    azure_openai: Optional[ModelProviderServiceConfigAzureOpenAiProviderConfig] = None
    """Configuration for Azure OpenAI. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_AZURE_OPENAI``."""

    bedrock_mantle: Optional[ModelProviderServiceConfigAmazonBedrockProviderConfig] = None
    """Configuration for Amazon Bedrock Mantle, with the same fields as ``amazon_bedrock``. Set this
    field when ``provider_type`` is ``EXTERNAL_MODEL_PROVIDER_TYPE_BEDROCK_MANTLE``."""

    custom: Optional[ModelProviderServiceConfigCustomProviderConfig] = None
    """Configuration for a custom OpenAI-compatible provider. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_CUSTOM``."""

    forward_headers: Optional[bool] = None
    """Whether to forward incoming HTTP headers to the upstream provider. Defaults to false and is
    configured for the entire provider service, not per request. Upstream authentication is
    configured separately in the provider-specific configuration."""

    forward_query_parameters: Optional[bool] = None
    """Whether to forward incoming query parameters to the upstream provider. Defaults to false and is
    configured for the entire provider service, not per request."""

    forward_unmanaged_paths: Optional[bool] = None
    """Whether to proxy paths that AI Gateway does not recognize as configured provider-native API
    types. Defaults to false. When true, these paths are forwarded unchanged to the upstream
    provider. When false, only recognized API paths are served. Enabling this broadens the upstream
    API surface exposed through the provider service. AI Gateway cannot evaluate Service Policies on
    opaque unmanaged requests, so unmanaged requests are rejected whenever Service Policies are
    attached to this securable."""

    gemini_enterprise: Optional[ModelProviderServiceConfigGeminiEnterpriseProviderConfig] = None
    """Configuration for Google Gemini Enterprise. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_GEMINI_ENTERPRISE``."""

    inference_table: Optional[InferenceTableConfig] = None
    """Payload logging configuration for requests sent directly to this provider service. Requests
    routed through a model service are captured by that model service's inference table instead."""

    microsoft_foundry: Optional[ModelProviderServiceConfigMicrosoftFoundryProviderConfig] = None
    """Configuration for Microsoft Foundry. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_MICROSOFT_FOUNDRY``."""

    openai: Optional[ModelProviderServiceConfigOpenAiProviderConfig] = None
    """Configuration for OpenAI. Set this field when ``provider_type`` is
    ``EXTERNAL_MODEL_PROVIDER_TYPE_OPENAI``."""

    pricing: Optional[ModelProviderServiceConfigProviderPricingConfig] = None
    """Pricing configuration for this provider service. An explicitly empty configuration is retained
    on Create and Update and applies no adjustment."""

    provider_type: Optional[ModelProviderServiceConfigExternalModelProviderType] = None
    """External model provider. Required on Create and immutable thereafter. Set the matching
    provider-specific configuration, such as ``openai``, ``azure_openai``, or ``amazon_bedrock``."""

    rate_limits: Optional[List[RateLimit]] = None
    """Rate limits for requests sent directly to this provider service. Requests routed through a model
    service use that model service's rate limits instead."""

    targets: Optional[List[ModelProviderServiceConfigModelTargetConfig]] = None
    """Models and provider-native API types exposed by this provider service. Each entry must include
    at least one ``native_api_types`` value. When ``allow_all_targets`` is false, at least one entry
    is required and model service destinations can reference only listed models. When
    ``allow_all_targets`` is true, models from the provider's built-in model catalog are also
    routable. CUSTOM providers must explicitly list their models here and cannot enable
    ``allow_all_targets``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.allow_all_targets is not None:
            body["allow_all_targets"] = self.allow_all_targets
        if self.amazon_bedrock:
            body["amazon_bedrock"] = self.amazon_bedrock.as_dict()
        if self.anthropic:
            body["anthropic"] = self.anthropic.as_dict()
        if self.azure_openai:
            body["azure_openai"] = self.azure_openai.as_dict()
        if self.bedrock_mantle:
            body["bedrock_mantle"] = self.bedrock_mantle.as_dict()
        if self.custom:
            body["custom"] = self.custom.as_dict()
        if self.forward_headers is not None:
            body["forward_headers"] = self.forward_headers
        if self.forward_query_parameters is not None:
            body["forward_query_parameters"] = self.forward_query_parameters
        if self.forward_unmanaged_paths is not None:
            body["forward_unmanaged_paths"] = self.forward_unmanaged_paths
        if self.gemini_enterprise:
            body["gemini_enterprise"] = self.gemini_enterprise.as_dict()
        if self.inference_table:
            body["inference_table"] = self.inference_table.as_dict()
        if self.microsoft_foundry:
            body["microsoft_foundry"] = self.microsoft_foundry.as_dict()
        if self.openai:
            body["openai"] = self.openai.as_dict()
        if self.pricing:
            body["pricing"] = self.pricing.as_dict()
        if self.provider_type is not None:
            body["provider_type"] = self.provider_type.value
        if self.rate_limits:
            body["rate_limits"] = [v.as_dict() for v in self.rate_limits]
        if self.targets:
            body["targets"] = [v.as_dict() for v in self.targets]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.allow_all_targets is not None:
            body["allow_all_targets"] = self.allow_all_targets
        if self.amazon_bedrock:
            body["amazon_bedrock"] = self.amazon_bedrock
        if self.anthropic:
            body["anthropic"] = self.anthropic
        if self.azure_openai:
            body["azure_openai"] = self.azure_openai
        if self.bedrock_mantle:
            body["bedrock_mantle"] = self.bedrock_mantle
        if self.custom:
            body["custom"] = self.custom
        if self.forward_headers is not None:
            body["forward_headers"] = self.forward_headers
        if self.forward_query_parameters is not None:
            body["forward_query_parameters"] = self.forward_query_parameters
        if self.forward_unmanaged_paths is not None:
            body["forward_unmanaged_paths"] = self.forward_unmanaged_paths
        if self.gemini_enterprise:
            body["gemini_enterprise"] = self.gemini_enterprise
        if self.inference_table:
            body["inference_table"] = self.inference_table
        if self.microsoft_foundry:
            body["microsoft_foundry"] = self.microsoft_foundry
        if self.openai:
            body["openai"] = self.openai
        if self.pricing:
            body["pricing"] = self.pricing
        if self.provider_type is not None:
            body["provider_type"] = self.provider_type
        if self.rate_limits:
            body["rate_limits"] = self.rate_limits
        if self.targets:
            body["targets"] = self.targets
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfig:
        """Deserializes the ModelProviderServiceConfig from a dictionary."""
        return cls(
            allow_all_targets=d.get("allow_all_targets", None),
            amazon_bedrock=_from_dict(d, "amazon_bedrock", ModelProviderServiceConfigAmazonBedrockProviderConfig),
            anthropic=_from_dict(d, "anthropic", ModelProviderServiceConfigAnthropicProviderConfig),
            azure_openai=_from_dict(d, "azure_openai", ModelProviderServiceConfigAzureOpenAiProviderConfig),
            bedrock_mantle=_from_dict(d, "bedrock_mantle", ModelProviderServiceConfigAmazonBedrockProviderConfig),
            custom=_from_dict(d, "custom", ModelProviderServiceConfigCustomProviderConfig),
            forward_headers=d.get("forward_headers", None),
            forward_query_parameters=d.get("forward_query_parameters", None),
            forward_unmanaged_paths=d.get("forward_unmanaged_paths", None),
            gemini_enterprise=_from_dict(
                d, "gemini_enterprise", ModelProviderServiceConfigGeminiEnterpriseProviderConfig
            ),
            inference_table=_from_dict(d, "inference_table", InferenceTableConfig),
            microsoft_foundry=_from_dict(
                d, "microsoft_foundry", ModelProviderServiceConfigMicrosoftFoundryProviderConfig
            ),
            openai=_from_dict(d, "openai", ModelProviderServiceConfigOpenAiProviderConfig),
            pricing=_from_dict(d, "pricing", ModelProviderServiceConfigProviderPricingConfig),
            provider_type=_enum(d, "provider_type", ModelProviderServiceConfigExternalModelProviderType),
            rate_limits=_repeated_dict(d, "rate_limits", RateLimit),
            targets=_repeated_dict(d, "targets", ModelProviderServiceConfigModelTargetConfig),
        )


@dataclass
class ModelProviderServiceConfigAmazonBedrockProviderConfig:
    """Amazon Bedrock provider configuration."""

    direct: Optional[ModelProviderServiceConfigAmazonBedrockProviderDirectConfig] = None
    """Amazon Bedrock region and authentication configuration."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAmazonBedrockProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAmazonBedrockProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAmazonBedrockProviderConfig:
        """Deserializes the ModelProviderServiceConfigAmazonBedrockProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigAmazonBedrockProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigAmazonBedrockProviderDirectConfig:
    """Direct form of Amazon Bedrock provider config.

    Authentication is one of two mutually exclusive modes, exactly one of which must be supplied on
    Create:

    - Access keys: set ``aws_access_key``, leave ``service_credential`` unset.
    - Unity Catalog service credential: set ``service_credential.name`` to the resource name
      ``credentials/{name}``, leave ``aws_access_key`` unset. The credential value lives in Unity
      Catalog and is referenced by name, not held on this message. Setting more than one mode is
      rejected."""

    aws_access_key: Optional[ModelProviderServiceConfigAwsAccessKey] = None
    """AWS access-key-pair authentication. Set ``access_key_id`` and ``secret_access_key.plaintext``.
    Mutually exclusive with ``service_credential``."""

    region: Optional[str] = None
    """AWS region where the Bedrock endpoint is hosted (e.g., ``us-east-1``). Required on Create."""

    service_credential: Optional[ModelProviderServiceConfigServiceCredential] = None
    """Reference to a Unity Catalog service credential authorizing Bedrock requests. On Create, supply
    ``service_credential.name`` in the form ``credentials/{name}``. Required on Create when using
    service-credential authentication; mutually exclusive with ``aws_access_key``. The credential is
    referenced by name; its value is not carried here. Only supported on AWS-hosted workspaces."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAmazonBedrockProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_access_key:
            body["aws_access_key"] = self.aws_access_key.as_dict()
        if self.region is not None:
            body["region"] = self.region
        if self.service_credential:
            body["service_credential"] = self.service_credential.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAmazonBedrockProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_access_key:
            body["aws_access_key"] = self.aws_access_key
        if self.region is not None:
            body["region"] = self.region
        if self.service_credential:
            body["service_credential"] = self.service_credential
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAmazonBedrockProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigAmazonBedrockProviderDirectConfig from a dictionary."""
        return cls(
            aws_access_key=_from_dict(d, "aws_access_key", ModelProviderServiceConfigAwsAccessKey),
            region=d.get("region", None),
            service_credential=_from_dict(d, "service_credential", ModelProviderServiceConfigServiceCredential),
        )


@dataclass
class ModelProviderServiceConfigAnthropicProviderConfig:
    """Anthropic provider configuration. Exactly one of ``direct`` or ``relayed`` must be set on
    Create; the two are mutually exclusive."""

    direct: Optional[ModelProviderServiceConfigAnthropicProviderDirectConfig] = None
    """Direct authentication with an API key supplied in ``direct.api_key.plaintext``. Required unless
    ``relayed`` is set."""

    relayed: Optional[ModelProviderServiceConfigAnthropicProviderRelayedConfig] = None
    """Relayed authentication. Each inference request supplies the caller's OAuth token, which is
    forwarded to Anthropic. No Anthropic credential is stored. Mutually exclusive with ``direct``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        if self.relayed:
            body["relayed"] = self.relayed.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        if self.relayed:
            body["relayed"] = self.relayed
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAnthropicProviderConfig:
        """Deserializes the ModelProviderServiceConfigAnthropicProviderConfig from a dictionary."""
        return cls(
            direct=_from_dict(d, "direct", ModelProviderServiceConfigAnthropicProviderDirectConfig),
            relayed=_from_dict(d, "relayed", ModelProviderServiceConfigAnthropicProviderRelayedConfig),
        )


@dataclass
class ModelProviderServiceConfigAnthropicProviderDirectConfig:
    """Direct form of Anthropic provider config."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Anthropic API key. Required when creating the service. Supply the value in
    ``api_key.plaintext``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAnthropicProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigAnthropicProviderDirectConfig from a dictionary."""
        return cls(api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret))


@dataclass
class ModelProviderServiceConfigAnthropicProviderRelayedConfig:
    """Relayed Anthropic provider configuration. Each inference request supplies the caller's OAuth
    token, which is forwarded to Anthropic. No Anthropic credential is stored."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderRelayedConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAnthropicProviderRelayedConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAnthropicProviderRelayedConfig:
        """Deserializes the ModelProviderServiceConfigAnthropicProviderRelayedConfig from a dictionary."""
        return cls()


@dataclass
class ModelProviderServiceConfigAwsAccessKey:
    """AWS access-key-pair auth for Amazon Bedrock: a SigV4-signing key pair."""

    access_key_id: Optional[str] = None
    """AWS access key ID. Required on Create when using access-key auth. Treated as username-equivalent
    (not a secret value): round-trips on reads and is scrubbed from audit logs."""

    secret_access_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """AWS secret access key paired with ``access_key_id``. Required when creating a service with
    access-key authentication. Supply the value in ``secret_access_key.plaintext``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAwsAccessKey into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.secret_access_key:
            body["secret_access_key"] = self.secret_access_key.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAwsAccessKey into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.secret_access_key:
            body["secret_access_key"] = self.secret_access_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAwsAccessKey:
        """Deserializes the ModelProviderServiceConfigAwsAccessKey from a dictionary."""
        return cls(
            access_key_id=d.get("access_key_id", None),
            secret_access_key=_from_dict(d, "secret_access_key", ModelProviderServiceConfigProviderSecret),
        )


@dataclass
class ModelProviderServiceConfigAzureOpenAiProviderConfig:
    """Azure OpenAI provider configuration."""

    direct: Optional[ModelProviderServiceConfigAzureOpenAiProviderDirectConfig] = None
    """Azure OpenAI endpoint and authentication configuration."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAzureOpenAiProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAzureOpenAiProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAzureOpenAiProviderConfig:
        """Deserializes the ModelProviderServiceConfigAzureOpenAiProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigAzureOpenAiProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigAzureOpenAiProviderDirectConfig:
    """Direct form of Azure OpenAI provider config. Exactly one of three mutually-exclusive auth modes
    must be supplied on Create:

    - API key: set ``api_key``, leave ``entra_service_principal`` and ``service_credential`` unset.
    - Entra ID (service principal): set ``entra_service_principal``, leave ``api_key`` and
      ``service_credential`` unset.
    - Unity Catalog service credential: set ``service_credential.name`` to the resource name
      ``credentials/{name}``, leave ``api_key`` and ``entra_service_principal`` unset. The
      credential value lives in Unity Catalog and is referenced by name, not held on this message.
      Only supported on Azure-hosted workspaces. Setting more than one mode is rejected."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Azure OpenAI API key. Supply the value in ``api_key.plaintext``. Mutually exclusive with Entra
    ID and Unity Catalog service credential authentication."""

    base_url: Optional[str] = None
    """Full Azure OpenAI endpoint base URL, e.g. ``https://myresource.openai.azure.com``. Required on
    Create."""

    entra_service_principal: Optional[ModelProviderServiceConfigEntraServicePrincipal] = None
    """Entra ID service-principal authentication. Set ``tenant_id``, ``client_id``, and
    ``client_secret.plaintext``. Mutually exclusive with ``api_key`` and ``service_credential``."""

    service_credential: Optional[ModelProviderServiceConfigServiceCredential] = None
    """Reference to a Unity Catalog service credential authorizing Azure OpenAI requests. On Create,
    supply ``service_credential.name`` in the form ``credentials/{name}``. Required on Create when
    using service-credential authentication; mutually exclusive with ``api_key`` and
    ``entra_service_principal``. The credential is referenced by name; its value is not carried
    here. Only supported on Azure-hosted workspaces."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAzureOpenAiProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.entra_service_principal:
            body["entra_service_principal"] = self.entra_service_principal.as_dict()
        if self.service_credential:
            body["service_credential"] = self.service_credential.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigAzureOpenAiProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.entra_service_principal:
            body["entra_service_principal"] = self.entra_service_principal
        if self.service_credential:
            body["service_credential"] = self.service_credential
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigAzureOpenAiProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigAzureOpenAiProviderDirectConfig from a dictionary."""
        return cls(
            api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret),
            base_url=d.get("base_url", None),
            entra_service_principal=_from_dict(
                d, "entra_service_principal", ModelProviderServiceConfigEntraServicePrincipal
            ),
            service_credential=_from_dict(d, "service_credential", ModelProviderServiceConfigServiceCredential),
        )


@dataclass
class ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth:
    """Header-based API-key authentication for a custom provider: the secret is forwarded on outbound
    requests under a caller-chosen HTTP header, as ``<api_key_name>: <api_key_value>``."""

    api_key_name: Optional[str] = None
    """HTTP header name that carries the API key on outbound requests (e.g.,
    ``Ocp-Apim-Subscription-Key``). The value forwarded under this header is supplied via
    ``api_key_value``."""

    api_key_value: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Secret value forwarded under the ``api_key_name`` header on outbound requests. Supply the value
    in ``api_key_value.plaintext``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key_name is not None:
            body["api_key_name"] = self.api_key_name
        if self.api_key_value:
            body["api_key_value"] = self.api_key_value.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key_name is not None:
            body["api_key_name"] = self.api_key_name
        if self.api_key_value:
            body["api_key_value"] = self.api_key_value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth:
        """Deserializes the ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth from a dictionary."""
        return cls(
            api_key_name=d.get("api_key_name", None),
            api_key_value=_from_dict(d, "api_key_value", ModelProviderServiceConfigProviderSecret),
        )


@dataclass
class ModelProviderServiceConfigCustomProviderConfig:
    """Custom OpenAI-compatible provider configuration."""

    direct: Optional[ModelProviderServiceConfigCustomProviderDirectConfig] = None
    """Endpoint and authentication configuration for the custom provider."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigCustomProviderConfig:
        """Deserializes the ModelProviderServiceConfigCustomProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigCustomProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigCustomProviderDirectConfig:
    """Direct form of a custom provider configuration. Set ``api_key`` to send the secret as an
    ``Authorization`` bearer token, or ``header_auth`` to forward it under a caller-chosen HTTP
    header."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Bearer token forwarded in the ``Authorization`` header. Supply the value in
    ``api_key.plaintext``."""

    base_url: Optional[str] = None
    """Endpoint URL of the OpenAI-compatible service (e.g., ``https://api.example.com/v1``). Required
    on Create."""

    header_auth: Optional[ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth] = None
    """Header-based API-key auth: the secret is forwarded on outbound requests under a caller-chosen
    HTTP header rather than as an ``Authorization`` bearer token. Set this instead of ``api_key``
    for header auth."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.header_auth:
            body["header_auth"] = self.header_auth.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigCustomProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.header_auth:
            body["header_auth"] = self.header_auth
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigCustomProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigCustomProviderDirectConfig from a dictionary."""
        return cls(
            api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret),
            base_url=d.get("base_url", None),
            header_auth=_from_dict(d, "header_auth", ModelProviderServiceConfigCustomProviderApiKeyHeaderAuth),
        )


@dataclass
class ModelProviderServiceConfigEntraServicePrincipal:
    """Entra ID (Azure AD) service-principal authentication. The ``tenant_id`` and ``client_id``
    identify the service principal, and ``client_secret`` authenticates it. AI Gateway exchanges
    these credentials for an Entra bearer token for requests to Azure OpenAI or Microsoft Foundry."""

    client_id: Optional[str] = None
    """Entra ID client (application) ID. Required on Create."""

    client_secret: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Entra ID client secret. Supply the value in ``client_secret.plaintext``."""

    tenant_id: Optional[str] = None
    """Entra ID (Azure AD) tenant ID. Required on Create."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigEntraServicePrincipal into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.client_id is not None:
            body["client_id"] = self.client_id
        if self.client_secret:
            body["client_secret"] = self.client_secret.as_dict()
        if self.tenant_id is not None:
            body["tenant_id"] = self.tenant_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigEntraServicePrincipal into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.client_id is not None:
            body["client_id"] = self.client_id
        if self.client_secret:
            body["client_secret"] = self.client_secret
        if self.tenant_id is not None:
            body["tenant_id"] = self.tenant_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigEntraServicePrincipal:
        """Deserializes the ModelProviderServiceConfigEntraServicePrincipal from a dictionary."""
        return cls(
            client_id=d.get("client_id", None),
            client_secret=_from_dict(d, "client_secret", ModelProviderServiceConfigProviderSecret),
            tenant_id=d.get("tenant_id", None),
        )


class ModelProviderServiceConfigExternalModelProviderType(Enum):
    """External LLM provider for an EXTERNAL_FOUNDATION_MODEL destination."""

    EXTERNAL_MODEL_PROVIDER_TYPE_AMAZON_BEDROCK = "EXTERNAL_MODEL_PROVIDER_TYPE_AMAZON_BEDROCK"
    EXTERNAL_MODEL_PROVIDER_TYPE_ANTHROPIC = "EXTERNAL_MODEL_PROVIDER_TYPE_ANTHROPIC"
    EXTERNAL_MODEL_PROVIDER_TYPE_AZURE_OPENAI = "EXTERNAL_MODEL_PROVIDER_TYPE_AZURE_OPENAI"
    EXTERNAL_MODEL_PROVIDER_TYPE_BEDROCK_MANTLE = "EXTERNAL_MODEL_PROVIDER_TYPE_BEDROCK_MANTLE"
    EXTERNAL_MODEL_PROVIDER_TYPE_CUSTOM = "EXTERNAL_MODEL_PROVIDER_TYPE_CUSTOM"
    EXTERNAL_MODEL_PROVIDER_TYPE_GEMINI_ENTERPRISE = "EXTERNAL_MODEL_PROVIDER_TYPE_GEMINI_ENTERPRISE"
    EXTERNAL_MODEL_PROVIDER_TYPE_MICROSOFT_FOUNDRY = "EXTERNAL_MODEL_PROVIDER_TYPE_MICROSOFT_FOUNDRY"
    EXTERNAL_MODEL_PROVIDER_TYPE_OPENAI = "EXTERNAL_MODEL_PROVIDER_TYPE_OPENAI"


@dataclass
class ModelProviderServiceConfigGeminiEnterpriseProviderConfig:
    """Gemini Enterprise provider configuration."""

    direct: Optional[ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig] = None
    """Gemini Enterprise project, region, and authentication configuration."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigGeminiEnterpriseProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigGeminiEnterpriseProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigGeminiEnterpriseProviderConfig:
        """Deserializes the ModelProviderServiceConfigGeminiEnterpriseProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig:
    """Direct Gemini Enterprise provider configuration. An API key is required when creating the
    service."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Google Gemini Enterprise API key. Required when creating the service. Supply the value in
    ``api_key.plaintext``."""

    project_id: Optional[str] = None
    """GCP project ID hosting the Gemini Enterprise endpoint. Required on Create."""

    region: Optional[str] = None
    """GCP region of the Gemini Enterprise endpoint (e.g., ``us-central1``). Required on Create."""

    service_credential: Optional[ModelProviderServiceConfigServiceCredential] = None
    """Reference to a Unity Catalog service credential authorizing Gemini Enterprise requests. On
    Create, supply ``service_credential.name`` as ``credentials/{name}``; required when using
    service-credential authentication and mutually exclusive with ``api_key``. The credential is
    referenced by name; its value is not carried here. On read, the resolved ``id`` and
    ``is_deleted`` are also populated. Supported only on GCP-hosted workspaces."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        if self.project_id is not None:
            body["project_id"] = self.project_id
        if self.region is not None:
            body["region"] = self.region
        if self.service_credential:
            body["service_credential"] = self.service_credential.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        if self.project_id is not None:
            body["project_id"] = self.project_id
        if self.region is not None:
            body["region"] = self.region
        if self.service_credential:
            body["service_credential"] = self.service_credential
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigGeminiEnterpriseProviderDirectConfig from a dictionary."""
        return cls(
            api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret),
            project_id=d.get("project_id", None),
            region=d.get("region", None),
            service_credential=_from_dict(d, "service_credential", ModelProviderServiceConfigServiceCredential),
        )


@dataclass
class ModelProviderServiceConfigMicrosoftFoundryProviderConfig:
    """Microsoft Foundry provider configuration."""

    direct: Optional[ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig] = None
    """Microsoft Foundry endpoint and authentication configuration."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigMicrosoftFoundryProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigMicrosoftFoundryProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigMicrosoftFoundryProviderConfig:
        """Deserializes the ModelProviderServiceConfigMicrosoftFoundryProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig:
    """Direct form of Microsoft Foundry provider config.

    Authentication is one of three mutually exclusive modes, exactly one of which must be supplied
    on Create:

    - API key: set ``api_key``, leave ``entra_service_principal`` and ``service_credential`` unset.
    - Entra ID (service principal): set ``entra_service_principal``, leave ``api_key`` and
      ``service_credential`` unset. AI Gateway exchanges these for an Entra bearer token on outbound
      requests via the OAuth2 client-credentials grant.
    - Unity Catalog service credential: set ``service_credential.name`` to the resource name
      ``credentials/{name}``, leave ``api_key`` and ``entra_service_principal`` unset. The
      credential value lives in Unity Catalog and is referenced by name, not held on this message.
      Only supported on Azure-hosted workspaces. Setting more than one mode is rejected."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """Microsoft Foundry API key. Supply the value in ``api_key.plaintext``. Mutually exclusive with
    Entra ID and Unity Catalog service credential authentication."""

    base_url: Optional[str] = None
    """Microsoft Foundry endpoint URL. Required on Create."""

    entra_service_principal: Optional[ModelProviderServiceConfigEntraServicePrincipal] = None
    """Entra ID service-principal authentication. Set ``tenant_id``, ``client_id``, and
    ``client_secret.plaintext``. Mutually exclusive with ``api_key`` and ``service_credential``."""

    service_credential: Optional[ModelProviderServiceConfigServiceCredential] = None
    """Reference to a Unity Catalog service credential authorizing Microsoft Foundry requests. On
    Create, supply ``service_credential.name`` in the form ``credentials/{name}``. Required on
    Create when using service-credential authentication; mutually exclusive with ``api_key`` and
    ``entra_service_principal``. The credential is referenced by name; its value is not carried
    here. Only supported on Azure-hosted workspaces."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.entra_service_principal:
            body["entra_service_principal"] = self.entra_service_principal.as_dict()
        if self.service_credential:
            body["service_credential"] = self.service_credential.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.entra_service_principal:
            body["entra_service_principal"] = self.entra_service_principal
        if self.service_credential:
            body["service_credential"] = self.service_credential
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigMicrosoftFoundryProviderDirectConfig from a dictionary."""
        return cls(
            api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret),
            base_url=d.get("base_url", None),
            entra_service_principal=_from_dict(
                d, "entra_service_principal", ModelProviderServiceConfigEntraServicePrincipal
            ),
            service_credential=_from_dict(d, "service_credential", ModelProviderServiceConfigServiceCredential),
        )


@dataclass
class ModelProviderServiceConfigModelTargetConfig:
    """Model target configuration shared by model provider service targets and external model
    destinations on model services."""

    model: str
    """Provider-side model identifier, such as ``gpt-5`` or ``claude-opus-4-7``. This identifies a
    model at the upstream provider; it is not a Unity Catalog model resource."""

    endpoint_route: Optional[str] = None
    """Relative path appended to a custom provider's ``base_url`` for this model, such as
    ``serve/openai/chat``. Nonempty values are only supported for custom model provider service
    targets; other provider types reject them. Model service destinations do not support this field.
    Do not include URI templates, queries, or fragments. When empty, ``base_url`` is used unchanged."""

    native_api_types: Optional[List[str]] = None
    """Provider-native API types supported by this model, such as ``openai/v1/chat/completions``. A
    model provider service target requires at least one value. A model service destination may omit
    the list to use the matching provider service target's types when available. AI Gateway uses the
    selected types for translation. At most 64 entries of 256 characters each are allowed."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigModelTargetConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.endpoint_route is not None:
            body["endpoint_route"] = self.endpoint_route
        if self.model is not None:
            body["model"] = self.model
        if self.native_api_types:
            body["native_api_types"] = [v for v in self.native_api_types]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigModelTargetConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.endpoint_route is not None:
            body["endpoint_route"] = self.endpoint_route
        if self.model is not None:
            body["model"] = self.model
        if self.native_api_types:
            body["native_api_types"] = self.native_api_types
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigModelTargetConfig:
        """Deserializes the ModelProviderServiceConfigModelTargetConfig from a dictionary."""
        return cls(
            endpoint_route=d.get("endpoint_route", None),
            model=d.get("model", None),
            native_api_types=d.get("native_api_types", None),
        )


@dataclass
class ModelProviderServiceConfigOpenAiProviderConfig:
    """OpenAI provider configuration."""

    direct: Optional[ModelProviderServiceConfigOpenAiProviderDirectConfig] = None
    """OpenAI configuration with an API key supplied in the request."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigOpenAiProviderConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.direct:
            body["direct"] = self.direct.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigOpenAiProviderConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.direct:
            body["direct"] = self.direct
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigOpenAiProviderConfig:
        """Deserializes the ModelProviderServiceConfigOpenAiProviderConfig from a dictionary."""
        return cls(direct=_from_dict(d, "direct", ModelProviderServiceConfigOpenAiProviderDirectConfig))


@dataclass
class ModelProviderServiceConfigOpenAiProviderDirectConfig:
    """Direct (inline-credentials) form of the OpenAI provider config."""

    api_key: Optional[ModelProviderServiceConfigProviderSecret] = None
    """OpenAI API key. Required when creating the service. Supply the value in ``api_key.plaintext``."""

    base_url: Optional[str] = None
    """Optional custom base URL. Defaults to ``https://api.openai.com/v1``. Use for
    OpenAI-API-compatible third-party endpoints or in-network proxies."""

    organization: Optional[str] = None
    """Optional OpenAI organization ID. When set, the platform forwards it as the
    ``OpenAI-Organization`` header."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigOpenAiProviderDirectConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key.as_dict()
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.organization is not None:
            body["organization"] = self.organization
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigOpenAiProviderDirectConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.api_key:
            body["api_key"] = self.api_key
        if self.base_url is not None:
            body["base_url"] = self.base_url
        if self.organization is not None:
            body["organization"] = self.organization
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigOpenAiProviderDirectConfig:
        """Deserializes the ModelProviderServiceConfigOpenAiProviderDirectConfig from a dictionary."""
        return cls(
            api_key=_from_dict(d, "api_key", ModelProviderServiceConfigProviderSecret),
            base_url=d.get("base_url", None),
            organization=d.get("organization", None),
        )


@dataclass
class ModelProviderServiceConfigProviderPricingConfig:
    """Pricing adjustments applied to this provider service's external-model spend estimates."""

    default_discount_basis_points: Optional[int] = None
    """Provider-wide adjustment to external-model spend estimates in basis points: 2000 = 20% off;
    -2000 = a 20% markup. Negative values have no lower bound beyond the int32 range. Values cannot
    exceed 10000 (100% off). An omitted value or zero leaves the estimate unchanged."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigProviderPricingConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_discount_basis_points is not None:
            body["default_discount_basis_points"] = self.default_discount_basis_points
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigProviderPricingConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_discount_basis_points is not None:
            body["default_discount_basis_points"] = self.default_discount_basis_points
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigProviderPricingConfig:
        """Deserializes the ModelProviderServiceConfigProviderPricingConfig from a dictionary."""
        return cls(default_discount_basis_points=d.get("default_discount_basis_points", None))


@dataclass
class ModelProviderServiceConfigProviderSecret:
    """A secret value supplied as part of an inline provider config. The caller supplies the value as
    inline ``plaintext`` on writes; the platform stores it encrypted. The ``plaintext`` field is
    ``INPUT_ONLY`` and never round-trips on reads."""

    plaintext: Optional[str] = None
    """Inline plaintext credential. The value is write-only and never round-trips on reads. Get and
    List responses omit ``plaintext``; the enclosing secret object remains present to indicate that
    a secret is configured."""

    secret_reference: Optional[ModelProviderServiceConfigSecretReference] = None
    """Reference to a customer-owned UC Secret that carries this secret value. The value is read at
    invoke time under the model provider service owner's access and is never copied onto the model
    provider service, so rotating the UC Secret takes effect with no change to the model provider
    service. On Create, supply ``secret_reference.name`` as ``secrets/{catalog}.{schema}.{secret}``."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigProviderSecret into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.plaintext is not None:
            body["plaintext"] = self.plaintext
        if self.secret_reference:
            body["secret_reference"] = self.secret_reference.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigProviderSecret into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.plaintext is not None:
            body["plaintext"] = self.plaintext
        if self.secret_reference:
            body["secret_reference"] = self.secret_reference
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigProviderSecret:
        """Deserializes the ModelProviderServiceConfigProviderSecret from a dictionary."""
        return cls(
            plaintext=d.get("plaintext", None),
            secret_reference=_from_dict(d, "secret_reference", ModelProviderServiceConfigSecretReference),
        )


@dataclass
class ModelProviderServiceConfigSecretReference:
    """Reference to a customer-owned UC Secret backing a secret-bearing provider field, in the
    ``ProviderSecret.secret_reference`` arm."""

    name: str
    """Resource name of the bound UC Secret, in the form ``secrets/{catalog}.{schema}.{secret}``. On
    Create the caller supplies the name here. On read it reflects the secret's current name at read
    time."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigSecretReference into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigSecretReference into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigSecretReference:
        """Deserializes the ModelProviderServiceConfigSecretReference from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class ModelProviderServiceConfigServiceCredential:
    """The customer-owned Unity Catalog service credential a model provider service uses to
    authenticate to its provider, referenced by name."""

    name: str
    """Resource name of the bound Unity Catalog service credential, in the form ``credentials/{name}``.
    Supply this field when creating the service or rebinding its credential. On read, it reflects
    the credential's current name."""

    def as_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigServiceCredential into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelProviderServiceConfigServiceCredential into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelProviderServiceConfigServiceCredential:
        """Deserializes the ModelProviderServiceConfigServiceCredential from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class ModelService:
    """A governed AI Gateway endpoint in Unity Catalog that routes inference requests to one or more
    destinations, such as a Databricks foundation model or an external model reached through a model
    provider service. Applies centralized access control, rate limits, and auditing to its traffic."""

    comment: Optional[str] = None
    """User-provided description."""

    config: Optional[ModelServiceConfig] = None
    """Destinations, routing, rate limits, and payload logging configuration. Required on Create. On
    Update, provide this field when ``update_mask`` contains ``config`` or one of its subpaths."""

    create_time: Optional[Timestamp] = None
    """Time the model service was created."""

    created_by: Optional[str] = None
    """Username of the user who created the model service."""

    effective_owner: Optional[str] = None
    """Username or group name of the model service owner."""

    etag: Optional[str] = None
    """Optimistic concurrency token returned on every read. To make an Update or Delete conditional,
    pass the last-read value in that request's ``etag`` field. In REST responses, this value is a
    base64 string; URL-encode it when setting the ``etag`` query parameter."""

    metastore_id: Optional[str] = None
    """Unique identifier of the metastore that contains the model service."""

    name: Optional[str] = None
    """Resource name of the model service. Format:
    ``model-services/{catalog}.{schema}.{model_service}``. Each ``{...}`` component is capped at 255
    characters individually. The server derives the name on Create from ``parent`` and
    ``model_service_id``; it is required and immutable on Update, Get, and Delete."""

    supported_api_types: Optional[List[str]] = None
    """API types supported across this service's destinations, such as ``openai/v1/chat/completions``,
    ``openai/v1/embeddings``, and ``mlflow/v1/chat/completions``. Derived from the backing models
    and providers at read time."""

    update_time: Optional[Timestamp] = None
    """Time the model service was last modified."""

    updated_by: Optional[str] = None
    """Username of the user who last updated the model service."""

    def as_dict(self) -> dict:
        """Serializes the ModelService into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config.as_dict()
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.supported_api_types:
            body["supported_api_types"] = [v for v in self.supported_api_types]
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelService into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.comment is not None:
            body["comment"] = self.comment
        if self.config:
            body["config"] = self.config
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.supported_api_types:
            body["supported_api_types"] = self.supported_api_types
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelService:
        """Deserializes the ModelService from a dictionary."""
        return cls(
            comment=d.get("comment", None),
            config=_from_dict(d, "config", ModelServiceConfig),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            effective_owner=d.get("effective_owner", None),
            etag=d.get("etag", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            supported_api_types=d.get("supported_api_types", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class ModelServiceConfig:
    """Operational configuration wrapped around the ModelService resource."""

    inference_table: Optional[InferenceTableConfig] = None
    """Configuration for logging request and response payloads to a Unity Catalog inference table. Omit
    this field to leave payload logging off."""

    rate_limits: Optional[List[RateLimit]] = None
    """Rate limits applied to requests routed through this model service."""

    routing: Optional[ModelServiceConfigRoutingConfig] = None
    """Routing configuration: the primary destinations that receive traffic and the fallback
    destinations tried when a primary destination fails."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.inference_table:
            body["inference_table"] = self.inference_table.as_dict()
        if self.rate_limits:
            body["rate_limits"] = [v.as_dict() for v in self.rate_limits]
        if self.routing:
            body["routing"] = self.routing.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.inference_table:
            body["inference_table"] = self.inference_table
        if self.rate_limits:
            body["rate_limits"] = self.rate_limits
        if self.routing:
            body["routing"] = self.routing
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfig:
        """Deserializes the ModelServiceConfig from a dictionary."""
        return cls(
            inference_table=_from_dict(d, "inference_table", InferenceTableConfig),
            rate_limits=_repeated_dict(d, "rate_limits", RateLimit),
            routing=_from_dict(d, "routing", ModelServiceConfigRoutingConfig),
        )


@dataclass
class ModelServiceConfigDestinationConfig:
    """A destination the model service can route traffic to. Exactly one of the per-type configs inside
    ``type_config`` must be set, and it must match ``destination_type``."""

    name: str
    """Label that identifies this destination. Names are compared case-insensitively and must be unique
    within the primary destinations and within the fallback destinations."""

    destination_type: ModelServiceConfigDestinationConfigDestinationType
    """Backing-model category. Provide the matching type-specific configuration and leave the other
    type-specific configurations unset."""

    external_model_config: Optional[ModelServiceConfigExternalModelConfig] = None
    """Configuration for an external model reached through a model provider service."""

    is_deleted: Optional[bool] = None
    """Whether the destination's backing model or model provider service has been deleted. The
    destination remains visible so you can identify the broken dependency. Requests cannot use this
    destination until the backing resource is restored or the destination is replaced."""

    pay_per_token_config: Optional[ModelServiceConfigPayPerTokenConfig] = None
    """Configuration for a pay-per-token Databricks foundation model."""

    provisioned_throughput_config: Optional[ModelServiceConfigProvisionedThroughputConfig] = None
    """Configuration for a provisioned-throughput Databricks foundation model."""

    traffic_percentage: Optional[int] = None
    """Percentage of primary traffic sent to this destination, from 0 to 100. Required when there is
    more than one primary destination, in which case the primary percentages must sum to 100; a
    single primary destination receives all traffic. Fallback destinations are ordered and do not
    use this field."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigDestinationConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_type is not None:
            body["destination_type"] = self.destination_type.value
        if self.external_model_config:
            body["external_model_config"] = self.external_model_config.as_dict()
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.name is not None:
            body["name"] = self.name
        if self.pay_per_token_config:
            body["pay_per_token_config"] = self.pay_per_token_config.as_dict()
        if self.provisioned_throughput_config:
            body["provisioned_throughput_config"] = self.provisioned_throughput_config.as_dict()
        if self.traffic_percentage is not None:
            body["traffic_percentage"] = self.traffic_percentage
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigDestinationConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_type is not None:
            body["destination_type"] = self.destination_type
        if self.external_model_config:
            body["external_model_config"] = self.external_model_config
        if self.is_deleted is not None:
            body["is_deleted"] = self.is_deleted
        if self.name is not None:
            body["name"] = self.name
        if self.pay_per_token_config:
            body["pay_per_token_config"] = self.pay_per_token_config
        if self.provisioned_throughput_config:
            body["provisioned_throughput_config"] = self.provisioned_throughput_config
        if self.traffic_percentage is not None:
            body["traffic_percentage"] = self.traffic_percentage
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigDestinationConfig:
        """Deserializes the ModelServiceConfigDestinationConfig from a dictionary."""
        return cls(
            destination_type=_enum(d, "destination_type", ModelServiceConfigDestinationConfigDestinationType),
            external_model_config=_from_dict(d, "external_model_config", ModelServiceConfigExternalModelConfig),
            is_deleted=d.get("is_deleted", None),
            name=d.get("name", None),
            pay_per_token_config=_from_dict(d, "pay_per_token_config", ModelServiceConfigPayPerTokenConfig),
            provisioned_throughput_config=_from_dict(
                d, "provisioned_throughput_config", ModelServiceConfigProvisionedThroughputConfig
            ),
            traffic_percentage=d.get("traffic_percentage", None),
        )


class ModelServiceConfigDestinationConfigDestinationType(Enum):
    """Backing-model category for a model service destination."""

    DESTINATION_TYPE_EXTERNAL_FOUNDATION_MODEL = "DESTINATION_TYPE_EXTERNAL_FOUNDATION_MODEL"
    DESTINATION_TYPE_PAY_PER_TOKEN_FOUNDATION_MODEL = "DESTINATION_TYPE_PAY_PER_TOKEN_FOUNDATION_MODEL"
    DESTINATION_TYPE_PROVISIONED_THROUGHPUT_FOUNDATION_MODEL = (
        "DESTINATION_TYPE_PROVISIONED_THROUGHPUT_FOUNDATION_MODEL"
    )


@dataclass
class ModelServiceConfigExternalModelConfig:
    """Configuration for an external-foundation-model destination. Provider auth and provider-specific
    cloud configuration are owned by a separate, governed ModelProviderService entity referenced via
    ``model_provider_service``; the platform resolves the provider at invocation time."""

    model_provider_service: str
    """Resource name of the governed ModelProviderService that owns provider auth and provider-specific
    configuration. Format: ``model-provider-services/{catalog}.{schema}.{model_provider_service}``.
    Each ``{...}`` component is capped at 255 characters individually."""

    target: ModelProviderServiceConfigModelTargetConfig
    """Routing target for the destination: the provider-side model selected from the referenced
    ModelProviderService's ``targets`` catalog, plus the unified API types the platform should
    translate to/from at request time."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigExternalModelConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model_provider_service is not None:
            body["model_provider_service"] = self.model_provider_service
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigExternalModelConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model_provider_service is not None:
            body["model_provider_service"] = self.model_provider_service
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigExternalModelConfig:
        """Deserializes the ModelServiceConfigExternalModelConfig from a dictionary."""
        return cls(
            model_provider_service=d.get("model_provider_service", None),
            target=_from_dict(d, "target", ModelProviderServiceConfigModelTargetConfig),
        )


@dataclass
class ModelServiceConfigFallbackConfig:
    """Fallback routing applied after a primary destination fails. Fallback destinations are tried in
    the listed order."""

    destinations: Optional[List[ModelServiceConfigDestinationConfig]] = None
    """Fallback destinations, tried in the listed order. At most 5 are allowed."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigFallbackConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destinations:
            body["destinations"] = [v.as_dict() for v in self.destinations]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigFallbackConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destinations:
            body["destinations"] = self.destinations
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigFallbackConfig:
        """Deserializes the ModelServiceConfigFallbackConfig from a dictionary."""
        return cls(destinations=_repeated_dict(d, "destinations", ModelServiceConfigDestinationConfig))


@dataclass
class ModelServiceConfigPayPerTokenConfig:
    """Configuration for a pay-per-token foundation-model destination. Identifies the foundation model
    by its UC resource name; the platform resolves it to a Model Serving endpoint at request time."""

    model: str
    """Resource name of the Unity Catalog foundation model. Pay-per-token foundation models live in the
    ``system.ai`` schema, so the name has the form ``models/system.ai.{model}``."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigPayPerTokenConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigPayPerTokenConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigPayPerTokenConfig:
        """Deserializes the ModelServiceConfigPayPerTokenConfig from a dictionary."""
        return cls(model=d.get("model", None))


@dataclass
class ModelServiceConfigProvisionedThroughputConfig:
    """Configuration for a provisioned-throughput foundation-model destination. References a
    pre-existing Model Serving endpoint that serves the model; sizing (provisioned throughput, burst
    scaling, model version) is owned by the Model Serving endpoint itself, not by this message."""

    model_serving_endpoint: str
    """Name of the backing Model Serving endpoint serving the provisioned- throughput foundation model,
    in the form ``serving-endpoints/{name}``. The same Unity Catalog model can be served on multiple
    Model Serving endpoints with different throughput, regions, or configurations. The caller
    selects the endpoint to which this destination routes. The endpoint must exist at create time."""

    model: Optional[str] = None
    """Resource name of the Unity Catalog model served by the backing endpoint, in the form
    ``models/{catalog}.{schema}.{model}``. Resolved from Model Serving when the model service is
    created or updated."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigProvisionedThroughputConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        if self.model_serving_endpoint is not None:
            body["model_serving_endpoint"] = self.model_serving_endpoint
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigProvisionedThroughputConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.model is not None:
            body["model"] = self.model
        if self.model_serving_endpoint is not None:
            body["model_serving_endpoint"] = self.model_serving_endpoint
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigProvisionedThroughputConfig:
        """Deserializes the ModelServiceConfigProvisionedThroughputConfig from a dictionary."""
        return cls(model=d.get("model", None), model_serving_endpoint=d.get("model_serving_endpoint", None))


@dataclass
class ModelServiceConfigRoutingConfig:
    """Routing configuration for a model service, nesting destinations and fallback under a single
    sub-message."""

    destinations: Optional[List[ModelServiceConfigDestinationConfig]] = None
    """Primary routing destinations. At most 10 are allowed. At least one is required on Create. On
    Update, provide this list when replacing the full ``config`` or updating
    ``config.routing.destinations``; other granular routing updates do not require resending
    destinations. The intermediate ``config.routing`` mask path is not supported."""

    fallback: Optional[ModelServiceConfigFallbackConfig] = None
    """Fallback routing applied after a primary destination fails. Fallback destinations are tried in
    the listed order."""

    def as_dict(self) -> dict:
        """Serializes the ModelServiceConfigRoutingConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destinations:
            body["destinations"] = [v.as_dict() for v in self.destinations]
        if self.fallback:
            body["fallback"] = self.fallback.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelServiceConfigRoutingConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destinations:
            body["destinations"] = self.destinations
        if self.fallback:
            body["fallback"] = self.fallback
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelServiceConfigRoutingConfig:
        """Deserializes the ModelServiceConfigRoutingConfig from a dictionary."""
        return cls(
            destinations=_repeated_dict(d, "destinations", ModelServiceConfigDestinationConfig),
            fallback=_from_dict(d, "fallback", ModelServiceConfigFallbackConfig),
        )


@dataclass
class ModelVersionInfo:
    """A numbered version of a registered model in Unity Catalog. A model version is identified by the
    full name of its parent registered model and its version number, or by an alias that points to
    it. See https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/."""

    aliases: Optional[List[RegisteredModelAlias]] = None
    """List of aliases associated with the model version"""

    catalog_name: Optional[str] = None
    """The name of the catalog containing the model version"""

    comment: Optional[str] = None
    """The comment attached to the model version"""

    created_at: Optional[int] = None
    """Time at which the model version was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """The identifier of the user who created the model version"""

    id: Optional[str] = None
    """The unique identifier of the model version"""

    metastore_id: Optional[str] = None
    """The unique identifier of the metastore containing the model version"""

    model_name: Optional[str] = None
    """The name of the parent registered model of the model version, relative to parent schema"""

    model_version_dependencies: Optional[DependencyList] = None
    """Model version dependencies, for feature-store packaged models"""

    run_id: Optional[str] = None
    """MLflow run ID used when creating the model version, if ``source`` was generated by an experiment
    run stored in an MLflow tracking server"""

    run_workspace_id: Optional[int] = None
    """ID of the Databricks workspace containing the MLflow run that generated this model version, if
    applicable"""

    schema_name: Optional[str] = None
    """The name of the schema containing the model version, relative to parent catalog"""

    source: Optional[str] = None
    """URI indicating the location of the source artifacts (files) for the model version"""

    status: Optional[ModelVersionInfoStatus] = None
    """Current status of the model version. Newly created model versions start in PENDING_REGISTRATION
    status, then move to READY status once the model version files are uploaded and the model
    version is finalized. Only model versions in READY status can be loaded for inference or served."""

    storage_location: Optional[str] = None
    """The storage location on the cloud under which model version data files are stored"""

    updated_at: Optional[int] = None
    """Time at which the model version was last updated, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """The identifier of the user who updated the model version last time"""

    version: Optional[int] = None
    """Integer model version number, used to reference the model version in API requests."""

    def as_dict(self) -> dict:
        """Serializes the ModelVersionInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aliases:
            body["aliases"] = [v.as_dict() for v in self.aliases]
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.id is not None:
            body["id"] = self.id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.model_version_dependencies:
            body["model_version_dependencies"] = self.model_version_dependencies.as_dict()
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_workspace_id is not None:
            body["run_workspace_id"] = self.run_workspace_id
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status.value
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ModelVersionInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aliases:
            body["aliases"] = self.aliases
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.id is not None:
            body["id"] = self.id
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.model_version_dependencies:
            body["model_version_dependencies"] = self.model_version_dependencies
        if self.run_id is not None:
            body["run_id"] = self.run_id
        if self.run_workspace_id is not None:
            body["run_workspace_id"] = self.run_workspace_id
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.source is not None:
            body["source"] = self.source
        if self.status is not None:
            body["status"] = self.status
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ModelVersionInfo:
        """Deserializes the ModelVersionInfo from a dictionary."""
        return cls(
            aliases=_repeated_dict(d, "aliases", RegisteredModelAlias),
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            id=d.get("id", None),
            metastore_id=d.get("metastore_id", None),
            model_name=d.get("model_name", None),
            model_version_dependencies=_from_dict(d, "model_version_dependencies", DependencyList),
            run_id=d.get("run_id", None),
            run_workspace_id=d.get("run_workspace_id", None),
            schema_name=d.get("schema_name", None),
            source=d.get("source", None),
            status=_enum(d, "status", ModelVersionInfoStatus),
            storage_location=d.get("storage_location", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            version=d.get("version", None),
        )


class ModelVersionInfoStatus(Enum):
    FAILED_REGISTRATION = "FAILED_REGISTRATION"
    MODEL_VERSION_STATUS_UNKNOWN = "MODEL_VERSION_STATUS_UNKNOWN"
    PENDING_REGISTRATION = "PENDING_REGISTRATION"
    READY = "READY"


@dataclass
class MonitorCronSchedule:
    quartz_cron_expression: str
    """The expression that determines when to run the monitor. See `examples
    <https://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/crontrigger.html>`__."""

    timezone_id: str
    """The timezone id (e.g., ``PST``) in which to evaluate the quartz expression."""

    pause_status: Optional[MonitorCronSchedulePauseStatus] = None
    """Read only field that indicates whether a schedule is paused or not."""

    def as_dict(self) -> dict:
        """Serializes the MonitorCronSchedule into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status.value
        if self.quartz_cron_expression is not None:
            body["quartz_cron_expression"] = self.quartz_cron_expression
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorCronSchedule into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.pause_status is not None:
            body["pause_status"] = self.pause_status
        if self.quartz_cron_expression is not None:
            body["quartz_cron_expression"] = self.quartz_cron_expression
        if self.timezone_id is not None:
            body["timezone_id"] = self.timezone_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorCronSchedule:
        """Deserializes the MonitorCronSchedule from a dictionary."""
        return cls(
            pause_status=_enum(d, "pause_status", MonitorCronSchedulePauseStatus),
            quartz_cron_expression=d.get("quartz_cron_expression", None),
            timezone_id=d.get("timezone_id", None),
        )


class MonitorCronSchedulePauseStatus(Enum):
    """Source link:
    https://src.dev.databricks.com/databricks/universe/-/blob/elastic-spark-common/api/messages/schedule.proto
    Monitoring workflow schedule pause status."""

    PAUSED = "PAUSED"
    UNPAUSED = "UNPAUSED"
    UNSPECIFIED = "UNSPECIFIED"


@dataclass
class MonitorDataClassificationConfig:
    """Data classification related configuration."""

    enabled: Optional[bool] = None
    """Whether to enable data classification."""

    def as_dict(self) -> dict:
        """Serializes the MonitorDataClassificationConfig into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enabled is not None:
            body["enabled"] = self.enabled
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorDataClassificationConfig into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enabled is not None:
            body["enabled"] = self.enabled
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorDataClassificationConfig:
        """Deserializes the MonitorDataClassificationConfig from a dictionary."""
        return cls(enabled=d.get("enabled", None))


@dataclass
class MonitorDestination:
    email_addresses: Optional[List[str]] = None
    """The list of email addresses to send the notification to. A maximum of 5 email addresses is
    supported."""

    def as_dict(self) -> dict:
        """Serializes the MonitorDestination into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.email_addresses:
            body["email_addresses"] = [v for v in self.email_addresses]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorDestination into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.email_addresses:
            body["email_addresses"] = self.email_addresses
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorDestination:
        """Deserializes the MonitorDestination from a dictionary."""
        return cls(email_addresses=d.get("email_addresses", None))


@dataclass
class MonitorInferenceLog:
    problem_type: MonitorInferenceLogProblemType
    """Problem type the model aims to solve."""

    timestamp_col: str
    """Column for the timestamp."""

    granularities: List[str]
    """List of granularities to use when aggregating data into time windows based on their timestamp."""

    prediction_col: str
    """Column for the prediction."""

    model_id_col: str
    """Column for the model identifier."""

    label_col: Optional[str] = None
    """Column for the label."""

    prediction_proba_col: Optional[str] = None
    """Column for prediction probabilities"""

    def as_dict(self) -> dict:
        """Serializes the MonitorInferenceLog into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.granularities:
            body["granularities"] = [v for v in self.granularities]
        if self.label_col is not None:
            body["label_col"] = self.label_col
        if self.model_id_col is not None:
            body["model_id_col"] = self.model_id_col
        if self.prediction_col is not None:
            body["prediction_col"] = self.prediction_col
        if self.prediction_proba_col is not None:
            body["prediction_proba_col"] = self.prediction_proba_col
        if self.problem_type is not None:
            body["problem_type"] = self.problem_type.value
        if self.timestamp_col is not None:
            body["timestamp_col"] = self.timestamp_col
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorInferenceLog into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.granularities:
            body["granularities"] = self.granularities
        if self.label_col is not None:
            body["label_col"] = self.label_col
        if self.model_id_col is not None:
            body["model_id_col"] = self.model_id_col
        if self.prediction_col is not None:
            body["prediction_col"] = self.prediction_col
        if self.prediction_proba_col is not None:
            body["prediction_proba_col"] = self.prediction_proba_col
        if self.problem_type is not None:
            body["problem_type"] = self.problem_type
        if self.timestamp_col is not None:
            body["timestamp_col"] = self.timestamp_col
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorInferenceLog:
        """Deserializes the MonitorInferenceLog from a dictionary."""
        return cls(
            granularities=d.get("granularities", None),
            label_col=d.get("label_col", None),
            model_id_col=d.get("model_id_col", None),
            prediction_col=d.get("prediction_col", None),
            prediction_proba_col=d.get("prediction_proba_col", None),
            problem_type=_enum(d, "problem_type", MonitorInferenceLogProblemType),
            timestamp_col=d.get("timestamp_col", None),
        )


class MonitorInferenceLogProblemType(Enum):
    PROBLEM_TYPE_CLASSIFICATION = "PROBLEM_TYPE_CLASSIFICATION"
    PROBLEM_TYPE_REGRESSION = "PROBLEM_TYPE_REGRESSION"


@dataclass
class MonitorInfo:
    output_schema_name: str
    """[Create:REQ Update:REQ] Schema where output tables are created. Needs to be in 2-level format
    {catalog}.{schema}"""

    table_name: str
    """[Create:ERR Update:IGN] UC table to monitor. Format: ``catalog.schema.table_name``"""

    status: MonitorInfoStatus
    """[Create:ERR Update:IGN] The monitor status."""

    profile_metrics_table_name: str
    """[Create:ERR Update:IGN] Table that stores profile metrics data. Format:
    ``catalog.schema.table_name``."""

    drift_metrics_table_name: str
    """[Create:ERR Update:IGN] Table that stores drift metrics data. Format:
    ``catalog.schema.table_name``."""

    monitor_version: int
    """[Create:ERR Update:IGN] Represents the current monitor configuration version in use. The version
    will be represented in a numeric fashion (1,2,3...). The field has flexibility to take on
    negative values, which can indicate corrupted monitor_version numbers."""

    assets_dir: Optional[str] = None
    """[Create:REQ Update:IGN] Field for specifying the absolute path to a custom directory to store
    data-monitoring assets. Normally prepopulated to a default user location via UI and Python APIs."""

    baseline_table_name: Optional[str] = None
    """[Create:OPT Update:OPT] Baseline table name. Baseline data is used to compute drift from the
    data in the monitored ``table_name``. The baseline table and the monitored table shall have the
    same schema."""

    custom_metrics: Optional[List[MonitorMetric]] = None
    """[Create:OPT Update:OPT] Custom metrics."""

    dashboard_id: Optional[str] = None
    """[Create:ERR Update:OPT] Id of dashboard that visualizes the computed metrics. This can be empty
    if the monitor is in PENDING state."""

    data_classification_config: Optional[MonitorDataClassificationConfig] = None
    """[Create:OPT Update:OPT] Data classification related config."""

    inference_log: Optional[MonitorInferenceLog] = None

    latest_monitor_failure_msg: Optional[str] = None
    """[Create:ERR Update:IGN] The latest error message for a monitor failure."""

    notifications: Optional[MonitorNotifications] = None
    """[Create:OPT Update:OPT] Field for specifying notification settings."""

    schedule: Optional[MonitorCronSchedule] = None
    """[Create:OPT Update:OPT] The monitor schedule."""

    slicing_exprs: Optional[List[str]] = None
    """[Create:OPT Update:OPT] List of column expressions to slice data with for targeted analysis. The
    data is grouped by each expression independently, resulting in a separate slice for each
    predicate and its complements. For example ``slicing_exprs=[“col_1”, “col_2 > 10”]``
    will generate the following slices: two slices for ``col_2 > 10`` (True and False), and one
    slice per unique value in ``col1``. For high-cardinality columns, only the top 100 unique values
    by frequency will generate slices."""

    snapshot: Optional[MonitorSnapshot] = None
    """Configuration for monitoring snapshot tables."""

    time_series: Optional[MonitorTimeSeries] = None
    """Configuration for monitoring time series tables."""

    def as_dict(self) -> dict:
        """Serializes the MonitorInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.assets_dir is not None:
            body["assets_dir"] = self.assets_dir
        if self.baseline_table_name is not None:
            body["baseline_table_name"] = self.baseline_table_name
        if self.custom_metrics:
            body["custom_metrics"] = [v.as_dict() for v in self.custom_metrics]
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.data_classification_config:
            body["data_classification_config"] = self.data_classification_config.as_dict()
        if self.drift_metrics_table_name is not None:
            body["drift_metrics_table_name"] = self.drift_metrics_table_name
        if self.inference_log:
            body["inference_log"] = self.inference_log.as_dict()
        if self.latest_monitor_failure_msg is not None:
            body["latest_monitor_failure_msg"] = self.latest_monitor_failure_msg
        if self.monitor_version is not None:
            body["monitor_version"] = self.monitor_version
        if self.notifications:
            body["notifications"] = self.notifications.as_dict()
        if self.output_schema_name is not None:
            body["output_schema_name"] = self.output_schema_name
        if self.profile_metrics_table_name is not None:
            body["profile_metrics_table_name"] = self.profile_metrics_table_name
        if self.schedule:
            body["schedule"] = self.schedule.as_dict()
        if self.slicing_exprs:
            body["slicing_exprs"] = [v for v in self.slicing_exprs]
        if self.snapshot:
            body["snapshot"] = self.snapshot.as_dict()
        if self.status is not None:
            body["status"] = self.status.value
        if self.table_name is not None:
            body["table_name"] = self.table_name
        if self.time_series:
            body["time_series"] = self.time_series.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.assets_dir is not None:
            body["assets_dir"] = self.assets_dir
        if self.baseline_table_name is not None:
            body["baseline_table_name"] = self.baseline_table_name
        if self.custom_metrics:
            body["custom_metrics"] = self.custom_metrics
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.data_classification_config:
            body["data_classification_config"] = self.data_classification_config
        if self.drift_metrics_table_name is not None:
            body["drift_metrics_table_name"] = self.drift_metrics_table_name
        if self.inference_log:
            body["inference_log"] = self.inference_log
        if self.latest_monitor_failure_msg is not None:
            body["latest_monitor_failure_msg"] = self.latest_monitor_failure_msg
        if self.monitor_version is not None:
            body["monitor_version"] = self.monitor_version
        if self.notifications:
            body["notifications"] = self.notifications
        if self.output_schema_name is not None:
            body["output_schema_name"] = self.output_schema_name
        if self.profile_metrics_table_name is not None:
            body["profile_metrics_table_name"] = self.profile_metrics_table_name
        if self.schedule:
            body["schedule"] = self.schedule
        if self.slicing_exprs:
            body["slicing_exprs"] = self.slicing_exprs
        if self.snapshot:
            body["snapshot"] = self.snapshot
        if self.status is not None:
            body["status"] = self.status
        if self.table_name is not None:
            body["table_name"] = self.table_name
        if self.time_series:
            body["time_series"] = self.time_series
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorInfo:
        """Deserializes the MonitorInfo from a dictionary."""
        return cls(
            assets_dir=d.get("assets_dir", None),
            baseline_table_name=d.get("baseline_table_name", None),
            custom_metrics=_repeated_dict(d, "custom_metrics", MonitorMetric),
            dashboard_id=d.get("dashboard_id", None),
            data_classification_config=_from_dict(d, "data_classification_config", MonitorDataClassificationConfig),
            drift_metrics_table_name=d.get("drift_metrics_table_name", None),
            inference_log=_from_dict(d, "inference_log", MonitorInferenceLog),
            latest_monitor_failure_msg=d.get("latest_monitor_failure_msg", None),
            monitor_version=_int64(d, "monitor_version"),
            notifications=_from_dict(d, "notifications", MonitorNotifications),
            output_schema_name=d.get("output_schema_name", None),
            profile_metrics_table_name=d.get("profile_metrics_table_name", None),
            schedule=_from_dict(d, "schedule", MonitorCronSchedule),
            slicing_exprs=d.get("slicing_exprs", None),
            snapshot=_from_dict(d, "snapshot", MonitorSnapshot),
            status=_enum(d, "status", MonitorInfoStatus),
            table_name=d.get("table_name", None),
            time_series=_from_dict(d, "time_series", MonitorTimeSeries),
        )


class MonitorInfoStatus(Enum):
    MONITOR_STATUS_ACTIVE = "MONITOR_STATUS_ACTIVE"
    MONITOR_STATUS_DELETE_PENDING = "MONITOR_STATUS_DELETE_PENDING"
    MONITOR_STATUS_ERROR = "MONITOR_STATUS_ERROR"
    MONITOR_STATUS_FAILED = "MONITOR_STATUS_FAILED"
    MONITOR_STATUS_PENDING = "MONITOR_STATUS_PENDING"


@dataclass
class MonitorMetric:
    """Custom metric definition."""

    name: str
    """Name of the metric in the output tables."""

    definition: str
    """Jinja template for a SQL expression that specifies how to compute the metric. See `create metric
    definition
    <https://docs.databricks.com/en/lakehouse-monitoring/custom-metrics.html#create-definition>`__."""

    input_columns: List[str]
    """A list of column names in the input table the metric should be computed for. Can use
    ``":table"`` to indicate that the metric needs information from multiple columns."""

    output_data_type: str
    """The output type of the custom metric."""

    type: MonitorMetricType
    """Can only be one of ``"CUSTOM_METRIC_TYPE_AGGREGATE"``, ``"CUSTOM_METRIC_TYPE_DERIVED"``, or
    ``"CUSTOM_METRIC_TYPE_DRIFT"``. The ``"CUSTOM_METRIC_TYPE_AGGREGATE"`` and
    ``"CUSTOM_METRIC_TYPE_DERIVED"`` metrics are computed on a single table, whereas the
    ``"CUSTOM_METRIC_TYPE_DRIFT"`` compare metrics across baseline and input table, or across the
    two consecutive time windows.
    
    - CUSTOM_METRIC_TYPE_AGGREGATE: only depend on the existing columns in your table
    - CUSTOM_METRIC_TYPE_DERIVED: depend on previously computed aggregate metrics
    - CUSTOM_METRIC_TYPE_DRIFT: depend on previously computed aggregate or derived metrics"""

    def as_dict(self) -> dict:
        """Serializes the MonitorMetric into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.definition is not None:
            body["definition"] = self.definition
        if self.input_columns:
            body["input_columns"] = [v for v in self.input_columns]
        if self.name is not None:
            body["name"] = self.name
        if self.output_data_type is not None:
            body["output_data_type"] = self.output_data_type
        if self.type is not None:
            body["type"] = self.type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorMetric into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.definition is not None:
            body["definition"] = self.definition
        if self.input_columns:
            body["input_columns"] = self.input_columns
        if self.name is not None:
            body["name"] = self.name
        if self.output_data_type is not None:
            body["output_data_type"] = self.output_data_type
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorMetric:
        """Deserializes the MonitorMetric from a dictionary."""
        return cls(
            definition=d.get("definition", None),
            input_columns=d.get("input_columns", None),
            name=d.get("name", None),
            output_data_type=d.get("output_data_type", None),
            type=_enum(d, "type", MonitorMetricType),
        )


class MonitorMetricType(Enum):
    """Can only be one of ``\"CUSTOM_METRIC_TYPE_AGGREGATE\"``, ``\"CUSTOM_METRIC_TYPE_DERIVED\"``, or
    ``\"CUSTOM_METRIC_TYPE_DRIFT\"``. The ``\"CUSTOM_METRIC_TYPE_AGGREGATE\"`` and
    ``\"CUSTOM_METRIC_TYPE_DERIVED\"`` metrics are computed on a single table, whereas the
    ``\"CUSTOM_METRIC_TYPE_DRIFT\"`` compare metrics across baseline and input table, or across the
    two consecutive time windows.

    - CUSTOM_METRIC_TYPE_AGGREGATE: only depend on the existing columns in your table
    - CUSTOM_METRIC_TYPE_DERIVED: depend on previously computed aggregate metrics
    - CUSTOM_METRIC_TYPE_DRIFT: depend on previously computed aggregate or derived metrics"""

    CUSTOM_METRIC_TYPE_AGGREGATE = "CUSTOM_METRIC_TYPE_AGGREGATE"
    CUSTOM_METRIC_TYPE_DERIVED = "CUSTOM_METRIC_TYPE_DERIVED"
    CUSTOM_METRIC_TYPE_DRIFT = "CUSTOM_METRIC_TYPE_DRIFT"


@dataclass
class MonitorNotifications:
    on_failure: Optional[MonitorDestination] = None
    """Destinations to send notifications on failure/timeout."""

    on_new_classification_tag_detected: Optional[MonitorDestination] = None
    """Destinations to send notifications on new classification tag detected."""

    def as_dict(self) -> dict:
        """Serializes the MonitorNotifications into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.on_failure:
            body["on_failure"] = self.on_failure.as_dict()
        if self.on_new_classification_tag_detected:
            body["on_new_classification_tag_detected"] = self.on_new_classification_tag_detected.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorNotifications into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.on_failure:
            body["on_failure"] = self.on_failure
        if self.on_new_classification_tag_detected:
            body["on_new_classification_tag_detected"] = self.on_new_classification_tag_detected
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorNotifications:
        """Deserializes the MonitorNotifications from a dictionary."""
        return cls(
            on_failure=_from_dict(d, "on_failure", MonitorDestination),
            on_new_classification_tag_detected=_from_dict(d, "on_new_classification_tag_detected", MonitorDestination),
        )


@dataclass
class MonitorRefreshInfo:
    refresh_id: int
    """Unique id of the refresh operation."""

    state: MonitorRefreshInfoState
    """The current state of the refresh."""

    start_time_ms: int
    """Time at which refresh operation was initiated (milliseconds since 1/1/1970 UTC)."""

    end_time_ms: Optional[int] = None
    """Time at which refresh operation completed (milliseconds since 1/1/1970 UTC)."""

    message: Optional[str] = None
    """An optional message to give insight into the current state of the job (e.g. FAILURE messages)."""

    trigger: Optional[MonitorRefreshInfoTrigger] = None
    """The method by which the refresh was triggered."""

    def as_dict(self) -> dict:
        """Serializes the MonitorRefreshInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.end_time_ms is not None:
            body["end_time_ms"] = self.end_time_ms
        if self.message is not None:
            body["message"] = self.message
        if self.refresh_id is not None:
            body["refresh_id"] = self.refresh_id
        if self.start_time_ms is not None:
            body["start_time_ms"] = self.start_time_ms
        if self.state is not None:
            body["state"] = self.state.value
        if self.trigger is not None:
            body["trigger"] = self.trigger.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorRefreshInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.end_time_ms is not None:
            body["end_time_ms"] = self.end_time_ms
        if self.message is not None:
            body["message"] = self.message
        if self.refresh_id is not None:
            body["refresh_id"] = self.refresh_id
        if self.start_time_ms is not None:
            body["start_time_ms"] = self.start_time_ms
        if self.state is not None:
            body["state"] = self.state
        if self.trigger is not None:
            body["trigger"] = self.trigger
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorRefreshInfo:
        """Deserializes the MonitorRefreshInfo from a dictionary."""
        return cls(
            end_time_ms=_int64(d, "end_time_ms"),
            message=d.get("message", None),
            refresh_id=_int64(d, "refresh_id"),
            start_time_ms=_int64(d, "start_time_ms"),
            state=_enum(d, "state", MonitorRefreshInfoState),
            trigger=_enum(d, "trigger", MonitorRefreshInfoTrigger),
        )


class MonitorRefreshInfoState(Enum):
    """The current state of the refresh."""

    CANCELED = "CANCELED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    UNKNOWN = "UNKNOWN"


class MonitorRefreshInfoTrigger(Enum):
    MANUAL = "MANUAL"
    SCHEDULE = "SCHEDULE"
    UNKNOWN_TRIGGER = "UNKNOWN_TRIGGER"


@dataclass
class MonitorRefreshListResponse:
    refreshes: Optional[List[MonitorRefreshInfo]] = None
    """List of refreshes."""

    def as_dict(self) -> dict:
        """Serializes the MonitorRefreshListResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.refreshes:
            body["refreshes"] = [v.as_dict() for v in self.refreshes]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorRefreshListResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.refreshes:
            body["refreshes"] = self.refreshes
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorRefreshListResponse:
        """Deserializes the MonitorRefreshListResponse from a dictionary."""
        return cls(refreshes=_repeated_dict(d, "refreshes", MonitorRefreshInfo))


@dataclass
class MonitorSnapshot:
    """Snapshot analysis configuration"""

    def as_dict(self) -> dict:
        """Serializes the MonitorSnapshot into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorSnapshot into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorSnapshot:
        """Deserializes the MonitorSnapshot from a dictionary."""
        return cls()


@dataclass
class MonitorTimeSeries:
    """Time series analysis configuration."""

    timestamp_col: str
    """Column for the timestamp."""

    granularities: List[str]
    """Granularities for aggregating data into time windows based on their timestamp. Currently the
    following static granularities are supported: {``\"5 minutes\"``, ``\"30 minutes\"``, ``\"1
    hour\"``, ``\"1 day\"``, ``\"\u003cn\u003e week(s)\"``, ``\"1 month\"``, ``\"1 year\"``}."""

    def as_dict(self) -> dict:
        """Serializes the MonitorTimeSeries into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.granularities:
            body["granularities"] = [v for v in self.granularities]
        if self.timestamp_col is not None:
            body["timestamp_col"] = self.timestamp_col
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the MonitorTimeSeries into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.granularities:
            body["granularities"] = self.granularities
        if self.timestamp_col is not None:
            body["timestamp_col"] = self.timestamp_col
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> MonitorTimeSeries:
        """Deserializes the MonitorTimeSeries from a dictionary."""
        return cls(granularities=d.get("granularities", None), timestamp_col=d.get("timestamp_col", None))


@dataclass
class NamedTableConstraint:
    name: str
    """The name of the constraint."""

    def as_dict(self) -> dict:
        """Serializes the NamedTableConstraint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the NamedTableConstraint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> NamedTableConstraint:
        """Deserializes the NamedTableConstraint from a dictionary."""
        return cls(name=d.get("name", None))


@dataclass
class NotificationDestination:
    destination_id: Optional[str] = None
    """The identifier for the destination. This is the email address for EMAIL destinations, the URL
    for URL destinations, or the unique Databricks notification destination ID for all other
    external destinations."""

    destination_type: Optional[DestinationType] = None
    """The type of the destination."""

    special_destination: Optional[SpecialDestination] = None
    """This field is used to denote whether the destination is the email of the owner of the securable
    object. The special destination cannot be assigned to a securable and only represents the
    default destination of the securable. The securable types that support default special
    destinations are: "catalog", "external_location", "connection", "credential", and "metastore".
    The **destination_type** of a **special_destination** is always EMAIL."""

    def as_dict(self) -> dict:
        """Serializes the NotificationDestination into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        if self.destination_type is not None:
            body["destination_type"] = self.destination_type.value
        if self.special_destination is not None:
            body["special_destination"] = self.special_destination.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the NotificationDestination into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.destination_id is not None:
            body["destination_id"] = self.destination_id
        if self.destination_type is not None:
            body["destination_type"] = self.destination_type
        if self.special_destination is not None:
            body["special_destination"] = self.special_destination
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> NotificationDestination:
        """Deserializes the NotificationDestination from a dictionary."""
        return cls(
            destination_id=d.get("destination_id", None),
            destination_type=_enum(d, "destination_type", DestinationType),
            special_destination=_enum(d, "special_destination", SpecialDestination),
        )


@dataclass
class OnlineTable:
    """Online Table information."""

    name: Optional[str] = None
    """Full three-part (catalog, schema, table) name of the table."""

    spec: Optional[OnlineTableSpec] = None
    """Specification of the online table."""

    status: Optional[OnlineTableStatus] = None
    """Online Table data synchronization status"""

    table_serving_url: Optional[str] = None
    """Data serving REST API URL for this table"""

    unity_catalog_provisioning_state: Optional[ProvisioningInfoState] = None
    """The provisioning state of the online table entity in Unity Catalog. This is distinct from the
    state of the data synchronization pipeline (i.e. the table may be in "ACTIVE" but the pipeline
    may be in "PROVISIONING" as it runs asynchronously)."""

    def as_dict(self) -> dict:
        """Serializes the OnlineTable into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.spec:
            body["spec"] = self.spec.as_dict()
        if self.status:
            body["status"] = self.status.as_dict()
        if self.table_serving_url is not None:
            body["table_serving_url"] = self.table_serving_url
        if self.unity_catalog_provisioning_state is not None:
            body["unity_catalog_provisioning_state"] = self.unity_catalog_provisioning_state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineTable into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.name is not None:
            body["name"] = self.name
        if self.spec:
            body["spec"] = self.spec
        if self.status:
            body["status"] = self.status
        if self.table_serving_url is not None:
            body["table_serving_url"] = self.table_serving_url
        if self.unity_catalog_provisioning_state is not None:
            body["unity_catalog_provisioning_state"] = self.unity_catalog_provisioning_state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineTable:
        """Deserializes the OnlineTable from a dictionary."""
        return cls(
            name=d.get("name", None),
            spec=_from_dict(d, "spec", OnlineTableSpec),
            status=_from_dict(d, "status", OnlineTableStatus),
            table_serving_url=d.get("table_serving_url", None),
            unity_catalog_provisioning_state=_enum(d, "unity_catalog_provisioning_state", ProvisioningInfoState),
        )


@dataclass
class OnlineTableSpec:
    """Specification of an online table."""

    perform_full_copy: Optional[bool] = None
    """Whether to create a full-copy pipeline -- a pipeline that stops after creates a full copy of the
    source table upon initialization and does not process any change data feeds (CDFs) afterwards.
    The pipeline can still be manually triggered afterwards, but it always perform a full copy of
    the source table and there are no incremental updates. This mode is useful for syncing views or
    tables without CDFs to online tables. Note that the full-copy pipeline only supports "triggered"
    scheduling policy."""

    pipeline_id: Optional[str] = None
    """ID of the associated pipeline. Generated by the server - cannot be set by the caller."""

    primary_key_columns: Optional[List[str]] = None
    """Primary Key columns to be used for data insert/update in the destination."""

    run_continuously: Optional[OnlineTableSpecContinuousSchedulingPolicy] = None
    """Pipeline runs continuously after generating the initial data."""

    run_triggered: Optional[OnlineTableSpecTriggeredSchedulingPolicy] = None
    """Pipeline stops after generating the initial data and can be triggered later (manually, through a
    cron job or through data triggers)"""

    source_table_full_name: Optional[str] = None
    """Three-part (catalog, schema, table) name of the source Delta table."""

    timeseries_key: Optional[str] = None
    """Time series key to deduplicate (tie-break) rows with the same primary key."""

    def as_dict(self) -> dict:
        """Serializes the OnlineTableSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.perform_full_copy is not None:
            body["perform_full_copy"] = self.perform_full_copy
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.primary_key_columns:
            body["primary_key_columns"] = [v for v in self.primary_key_columns]
        if self.run_continuously:
            body["run_continuously"] = self.run_continuously.as_dict()
        if self.run_triggered:
            body["run_triggered"] = self.run_triggered.as_dict()
        if self.source_table_full_name is not None:
            body["source_table_full_name"] = self.source_table_full_name
        if self.timeseries_key is not None:
            body["timeseries_key"] = self.timeseries_key
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineTableSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.perform_full_copy is not None:
            body["perform_full_copy"] = self.perform_full_copy
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.primary_key_columns:
            body["primary_key_columns"] = self.primary_key_columns
        if self.run_continuously:
            body["run_continuously"] = self.run_continuously
        if self.run_triggered:
            body["run_triggered"] = self.run_triggered
        if self.source_table_full_name is not None:
            body["source_table_full_name"] = self.source_table_full_name
        if self.timeseries_key is not None:
            body["timeseries_key"] = self.timeseries_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineTableSpec:
        """Deserializes the OnlineTableSpec from a dictionary."""
        return cls(
            perform_full_copy=d.get("perform_full_copy", None),
            pipeline_id=d.get("pipeline_id", None),
            primary_key_columns=d.get("primary_key_columns", None),
            run_continuously=_from_dict(d, "run_continuously", OnlineTableSpecContinuousSchedulingPolicy),
            run_triggered=_from_dict(d, "run_triggered", OnlineTableSpecTriggeredSchedulingPolicy),
            source_table_full_name=d.get("source_table_full_name", None),
            timeseries_key=d.get("timeseries_key", None),
        )


@dataclass
class OnlineTableSpecContinuousSchedulingPolicy:
    def as_dict(self) -> dict:
        """Serializes the OnlineTableSpecContinuousSchedulingPolicy into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineTableSpecContinuousSchedulingPolicy into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineTableSpecContinuousSchedulingPolicy:
        """Deserializes the OnlineTableSpecContinuousSchedulingPolicy from a dictionary."""
        return cls()


@dataclass
class OnlineTableSpecTriggeredSchedulingPolicy:
    def as_dict(self) -> dict:
        """Serializes the OnlineTableSpecTriggeredSchedulingPolicy into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineTableSpecTriggeredSchedulingPolicy into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineTableSpecTriggeredSchedulingPolicy:
        """Deserializes the OnlineTableSpecTriggeredSchedulingPolicy from a dictionary."""
        return cls()


class OnlineTableState(Enum):
    """The state of an online table."""

    OFFLINE = "OFFLINE"
    OFFLINE_FAILED = "OFFLINE_FAILED"
    ONLINE = "ONLINE"
    ONLINE_CONTINUOUS_UPDATE = "ONLINE_CONTINUOUS_UPDATE"
    ONLINE_NO_PENDING_UPDATE = "ONLINE_NO_PENDING_UPDATE"
    ONLINE_PIPELINE_FAILED = "ONLINE_PIPELINE_FAILED"
    ONLINE_TRIGGERED_UPDATE = "ONLINE_TRIGGERED_UPDATE"
    ONLINE_UPDATING_PIPELINE_RESOURCES = "ONLINE_UPDATING_PIPELINE_RESOURCES"
    PROVISIONING = "PROVISIONING"
    PROVISIONING_INITIAL_SNAPSHOT = "PROVISIONING_INITIAL_SNAPSHOT"
    PROVISIONING_PIPELINE_RESOURCES = "PROVISIONING_PIPELINE_RESOURCES"


@dataclass
class OnlineTableStatus:
    """Status of an online table."""

    continuous_update_status: Optional[ContinuousUpdateStatus] = None

    detailed_state: Optional[OnlineTableState] = None
    """The state of the online table."""

    failed_status: Optional[FailedStatus] = None

    message: Optional[str] = None
    """A text description of the current state of the online table."""

    provisioning_status: Optional[ProvisioningStatus] = None

    triggered_update_status: Optional[TriggeredUpdateStatus] = None

    def as_dict(self) -> dict:
        """Serializes the OnlineTableStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.continuous_update_status:
            body["continuous_update_status"] = self.continuous_update_status.as_dict()
        if self.detailed_state is not None:
            body["detailed_state"] = self.detailed_state.value
        if self.failed_status:
            body["failed_status"] = self.failed_status.as_dict()
        if self.message is not None:
            body["message"] = self.message
        if self.provisioning_status:
            body["provisioning_status"] = self.provisioning_status.as_dict()
        if self.triggered_update_status:
            body["triggered_update_status"] = self.triggered_update_status.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OnlineTableStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.continuous_update_status:
            body["continuous_update_status"] = self.continuous_update_status
        if self.detailed_state is not None:
            body["detailed_state"] = self.detailed_state
        if self.failed_status:
            body["failed_status"] = self.failed_status
        if self.message is not None:
            body["message"] = self.message
        if self.provisioning_status:
            body["provisioning_status"] = self.provisioning_status
        if self.triggered_update_status:
            body["triggered_update_status"] = self.triggered_update_status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OnlineTableStatus:
        """Deserializes the OnlineTableStatus from a dictionary."""
        return cls(
            continuous_update_status=_from_dict(d, "continuous_update_status", ContinuousUpdateStatus),
            detailed_state=_enum(d, "detailed_state", OnlineTableState),
            failed_status=_from_dict(d, "failed_status", FailedStatus),
            message=d.get("message", None),
            provisioning_status=_from_dict(d, "provisioning_status", ProvisioningStatus),
            triggered_update_status=_from_dict(d, "triggered_update_status", TriggeredUpdateStatus),
        )


@dataclass
class OptionSpec:
    """Spec of an allowed option on a securable kind and its attributes. This is mostly used by UI to
    provide user friendly hints and descriptions in order to facilitate the securable creation
    process."""

    allowed_values: Optional[List[str]] = None
    """For drop down / radio button selections, UI will want to know the possible input values, it can
    also be used by other option types to limit input selections."""

    default_value: Optional[str] = None
    """The default value of the option, for example, value '443' for 'port' option."""

    description: Optional[str] = None
    """A concise user facing description of what the input value of this option should look like."""

    hint: Optional[str] = None
    """The hint is used on the UI to suggest what the input value can possibly be like, for example:
    example.com for 'host' option. Unlike default value, it will not be applied automatically
    without user input."""

    is_copiable: Optional[bool] = None
    """Indicates whether an option should be displayed with copy button on the UI."""

    is_creatable: Optional[bool] = None
    """Indicates whether an option can be provided by users in the create/update path of an entity."""

    is_hidden: Optional[bool] = None
    """Is the option value not user settable and is thus not shown on the UI."""

    is_loggable: Optional[bool] = None
    """Specifies whether this option is safe to log, i.e. no sensitive information."""

    is_required: Optional[bool] = None
    """Is the option required."""

    is_secret: Optional[bool] = None
    """Is the option value considered secret and thus redacted on the UI."""

    is_updatable: Optional[bool] = None
    """Is the option updatable by users."""

    name: Optional[str] = None
    """The unique name of the option."""

    oauth_stage: Optional[OptionSpecOauthStage] = None
    """Specifies when the option value is displayed on the UI within the OAuth flow."""

    type: Optional[OptionSpecOptionType] = None
    """The type of the option."""

    def as_dict(self) -> dict:
        """Serializes the OptionSpec into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.allowed_values:
            body["allowed_values"] = [v for v in self.allowed_values]
        if self.default_value is not None:
            body["default_value"] = self.default_value
        if self.description is not None:
            body["description"] = self.description
        if self.hint is not None:
            body["hint"] = self.hint
        if self.is_copiable is not None:
            body["is_copiable"] = self.is_copiable
        if self.is_creatable is not None:
            body["is_creatable"] = self.is_creatable
        if self.is_hidden is not None:
            body["is_hidden"] = self.is_hidden
        if self.is_loggable is not None:
            body["is_loggable"] = self.is_loggable
        if self.is_required is not None:
            body["is_required"] = self.is_required
        if self.is_secret is not None:
            body["is_secret"] = self.is_secret
        if self.is_updatable is not None:
            body["is_updatable"] = self.is_updatable
        if self.name is not None:
            body["name"] = self.name
        if self.oauth_stage is not None:
            body["oauth_stage"] = self.oauth_stage.value
        if self.type is not None:
            body["type"] = self.type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the OptionSpec into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.allowed_values:
            body["allowed_values"] = self.allowed_values
        if self.default_value is not None:
            body["default_value"] = self.default_value
        if self.description is not None:
            body["description"] = self.description
        if self.hint is not None:
            body["hint"] = self.hint
        if self.is_copiable is not None:
            body["is_copiable"] = self.is_copiable
        if self.is_creatable is not None:
            body["is_creatable"] = self.is_creatable
        if self.is_hidden is not None:
            body["is_hidden"] = self.is_hidden
        if self.is_loggable is not None:
            body["is_loggable"] = self.is_loggable
        if self.is_required is not None:
            body["is_required"] = self.is_required
        if self.is_secret is not None:
            body["is_secret"] = self.is_secret
        if self.is_updatable is not None:
            body["is_updatable"] = self.is_updatable
        if self.name is not None:
            body["name"] = self.name
        if self.oauth_stage is not None:
            body["oauth_stage"] = self.oauth_stage
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> OptionSpec:
        """Deserializes the OptionSpec from a dictionary."""
        return cls(
            allowed_values=d.get("allowed_values", None),
            default_value=d.get("default_value", None),
            description=d.get("description", None),
            hint=d.get("hint", None),
            is_copiable=d.get("is_copiable", None),
            is_creatable=d.get("is_creatable", None),
            is_hidden=d.get("is_hidden", None),
            is_loggable=d.get("is_loggable", None),
            is_required=d.get("is_required", None),
            is_secret=d.get("is_secret", None),
            is_updatable=d.get("is_updatable", None),
            name=d.get("name", None),
            oauth_stage=_enum(d, "oauth_stage", OptionSpecOauthStage),
            type=_enum(d, "type", OptionSpecOptionType),
        )


class OptionSpecOauthStage(Enum):
    """During the OAuth flow, specifies which stage the option should be displayed in the UI.
    OAUTH_STAGE_UNSPECIFIED is the default value for options unrelated to the OAuth flow.
    BEFORE_AUTHORIZATION_CODE corresponds to options necessary to initiate the OAuth process.
    BEFORE_ACCESS_TOKEN corresponds to options that are necessary to create a foreign connection,
    but that should be displayed after the authorization code has already been received."""

    BEFORE_ACCESS_TOKEN = "BEFORE_ACCESS_TOKEN"
    BEFORE_AUTHORIZATION_CODE = "BEFORE_AUTHORIZATION_CODE"


class OptionSpecOptionType(Enum):
    """Type of the option, we purposely follow JavaScript types so that the UI can map the options to
    JS types. https://www.w3schools.com/js/js_datatypes.asp Enum is a special case that it's just
    string with selections."""

    OPTION_BIGINT = "OPTION_BIGINT"
    OPTION_BOOLEAN = "OPTION_BOOLEAN"
    OPTION_ENUM = "OPTION_ENUM"
    OPTION_MULTILINE_STRING = "OPTION_MULTILINE_STRING"
    OPTION_NUMBER = "OPTION_NUMBER"
    OPTION_SERVICE_CREDENTIAL = "OPTION_SERVICE_CREDENTIAL"
    OPTION_STRING = "OPTION_STRING"


class PathOperation(Enum):
    PATH_CREATE_TABLE = "PATH_CREATE_TABLE"
    PATH_READ = "PATH_READ"
    PATH_READ_WRITE = "PATH_READ_WRITE"


@dataclass
class PermissionsChange:
    add: Optional[List[Privilege]] = None
    """The set of privileges to add."""

    principal: Optional[str] = None
    """The principal whose privileges we are changing."""

    remove: Optional[List[Privilege]] = None
    """The set of privileges to remove."""

    def as_dict(self) -> dict:
        """Serializes the PermissionsChange into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.add:
            body["add"] = [v.value for v in self.add]
        if self.principal is not None:
            body["principal"] = self.principal
        if self.remove:
            body["remove"] = [v.value for v in self.remove]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PermissionsChange into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.add:
            body["add"] = self.add
        if self.principal is not None:
            body["principal"] = self.principal
        if self.remove:
            body["remove"] = self.remove
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PermissionsChange:
        """Deserializes the PermissionsChange from a dictionary."""
        return cls(
            add=_repeated_enum(d, "add", Privilege),
            principal=d.get("principal", None),
            remove=_repeated_enum(d, "remove", Privilege),
        )


@dataclass
class PipelineProgress:
    """Progress information of the Online Table data synchronization pipeline."""

    estimated_completion_time_seconds: Optional[float] = None
    """The estimated time remaining to complete this update in seconds."""

    latest_version_currently_processing: Optional[int] = None
    """The source table Delta version that was last processed by the pipeline. The pipeline may not
    have completely processed this version yet."""

    sync_progress_completion: Optional[float] = None
    """The completion ratio of this update. This is a number between 0 and 1."""

    synced_row_count: Optional[int] = None
    """The number of rows that have been synced in this update."""

    total_row_count: Optional[int] = None
    """The total number of rows that need to be synced in this update. This number may be an estimate."""

    def as_dict(self) -> dict:
        """Serializes the PipelineProgress into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.estimated_completion_time_seconds is not None:
            body["estimated_completion_time_seconds"] = self.estimated_completion_time_seconds
        if self.latest_version_currently_processing is not None:
            body["latest_version_currently_processing"] = self.latest_version_currently_processing
        if self.sync_progress_completion is not None:
            body["sync_progress_completion"] = self.sync_progress_completion
        if self.synced_row_count is not None:
            body["synced_row_count"] = self.synced_row_count
        if self.total_row_count is not None:
            body["total_row_count"] = self.total_row_count
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PipelineProgress into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.estimated_completion_time_seconds is not None:
            body["estimated_completion_time_seconds"] = self.estimated_completion_time_seconds
        if self.latest_version_currently_processing is not None:
            body["latest_version_currently_processing"] = self.latest_version_currently_processing
        if self.sync_progress_completion is not None:
            body["sync_progress_completion"] = self.sync_progress_completion
        if self.synced_row_count is not None:
            body["synced_row_count"] = self.synced_row_count
        if self.total_row_count is not None:
            body["total_row_count"] = self.total_row_count
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PipelineProgress:
        """Deserializes the PipelineProgress from a dictionary."""
        return cls(
            estimated_completion_time_seconds=d.get("estimated_completion_time_seconds", None),
            latest_version_currently_processing=_int64(d, "latest_version_currently_processing"),
            sync_progress_completion=d.get("sync_progress_completion", None),
            synced_row_count=_int64(d, "synced_row_count"),
            total_row_count=_int64(d, "total_row_count"),
        )


@dataclass
class PolicyFunctionArgument:
    """A positional argument passed to a row filter or column mask function. Distinguishes between
    column references and literals."""

    column: Optional[str] = None
    """A column reference."""

    constant: Optional[str] = None
    """A constant literal."""

    def as_dict(self) -> dict:
        """Serializes the PolicyFunctionArgument into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.constant is not None:
            body["constant"] = self.constant
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PolicyFunctionArgument into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column is not None:
            body["column"] = self.column
        if self.constant is not None:
            body["constant"] = self.constant
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PolicyFunctionArgument:
        """Deserializes the PolicyFunctionArgument from a dictionary."""
        return cls(column=d.get("column", None), constant=d.get("constant", None))


@dataclass
class PolicyInfo:
    to_principals: List[str]
    """List of user or group names that the policy applies to. Required on create and optional on
    update."""

    for_securable_type: SecurableType
    """Type of securables that the policy should take effect on. Required on create and optional on
    update."""

    policy_type: PolicyType
    """Type of the policy. Required on create."""

    column_mask: Optional[ColumnMaskOptions] = None
    """Options for column mask policies. Valid only if ``policy_type`` is ``POLICY_TYPE_COLUMN_MASK``.
    Required on create and optional on update. When specified on update, the new options will
    replace the existing options as a whole."""

    comment: Optional[str] = None
    """Optional description of the policy."""

    created_at: Optional[int] = None
    """Time at which the policy was created, in epoch milliseconds. Output only."""

    created_by: Optional[str] = None
    """Username of the user who created the policy. Output only."""

    deny: Optional[DenyOptions] = None
    """Options for deny policies. Valid only if ``policy_type`` is ``POLICY_TYPE_DENY``. Required on
    create and optional on update. When specified on update, the new options will replace the
    existing options as a whole."""

    except_principals: Optional[List[str]] = None
    """Optional list of user or group names that should be excluded from the policy."""

    governed_tags: Optional[List[GovernedTagReference]] = None
    """Governed tag keys and values referenced by this policy's conditions and function arguments.
    Output only."""

    grant: Optional[GrantOptions] = None
    """Options for grant policies. Valid only if ``policy_type`` is ``POLICY_TYPE_GRANT``. Required on
    create and optional on update. When specified on update, the new options will replace the
    existing options as a whole."""

    id: Optional[str] = None
    """Unique identifier of the policy. This field is output only and is generated by the system."""

    match_columns: Optional[List[MatchColumn]] = None
    """Optional list of condition expressions used to match table columns. Only valid when
    ``for_securable_type`` is ``TABLE``. When specified, the policy only applies to tables whose
    columns satisfy all match conditions."""

    name: Optional[str] = None
    """Name of the policy. Required on create and optional on update. To rename the policy, set
    ``name`` to a different value on update."""

    on_securable_fullname: Optional[str] = None
    """Full name of the securable on which the policy is defined. Required on create."""

    on_securable_type: Optional[SecurableType] = None
    """Type of the securable on which the policy is defined. Only ``CATALOG``, ``SCHEMA`` and ``TABLE``
    are supported at this moment. Required on create."""

    row_filter: Optional[RowFilterOptions] = None
    """Options for row filter policies. Valid only if ``policy_type`` is ``POLICY_TYPE_ROW_FILTER``.
    Required on create and optional on update. When specified on update, the new options will
    replace the existing options as a whole."""

    updated_at: Optional[int] = None
    """Time at which the policy was last modified, in epoch milliseconds. Output only."""

    updated_by: Optional[str] = None
    """Username of the user who last modified the policy. Output only."""

    when_condition: Optional[str] = None
    """Optional condition when the policy should take effect."""

    def as_dict(self) -> dict:
        """Serializes the PolicyInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column_mask:
            body["column_mask"] = self.column_mask.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.deny:
            body["deny"] = self.deny.as_dict()
        if self.except_principals:
            body["except_principals"] = [v for v in self.except_principals]
        if self.for_securable_type is not None:
            body["for_securable_type"] = self.for_securable_type.value
        if self.governed_tags:
            body["governed_tags"] = [v.as_dict() for v in self.governed_tags]
        if self.grant:
            body["grant"] = self.grant.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.match_columns:
            body["match_columns"] = [v.as_dict() for v in self.match_columns]
        if self.name is not None:
            body["name"] = self.name
        if self.on_securable_fullname is not None:
            body["on_securable_fullname"] = self.on_securable_fullname
        if self.on_securable_type is not None:
            body["on_securable_type"] = self.on_securable_type.value
        if self.policy_type is not None:
            body["policy_type"] = self.policy_type.value
        if self.row_filter:
            body["row_filter"] = self.row_filter.as_dict()
        if self.to_principals:
            body["to_principals"] = [v for v in self.to_principals]
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.when_condition is not None:
            body["when_condition"] = self.when_condition
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PolicyInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column_mask:
            body["column_mask"] = self.column_mask
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.deny:
            body["deny"] = self.deny
        if self.except_principals:
            body["except_principals"] = self.except_principals
        if self.for_securable_type is not None:
            body["for_securable_type"] = self.for_securable_type
        if self.governed_tags:
            body["governed_tags"] = self.governed_tags
        if self.grant:
            body["grant"] = self.grant
        if self.id is not None:
            body["id"] = self.id
        if self.match_columns:
            body["match_columns"] = self.match_columns
        if self.name is not None:
            body["name"] = self.name
        if self.on_securable_fullname is not None:
            body["on_securable_fullname"] = self.on_securable_fullname
        if self.on_securable_type is not None:
            body["on_securable_type"] = self.on_securable_type
        if self.policy_type is not None:
            body["policy_type"] = self.policy_type
        if self.row_filter:
            body["row_filter"] = self.row_filter
        if self.to_principals:
            body["to_principals"] = self.to_principals
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.when_condition is not None:
            body["when_condition"] = self.when_condition
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PolicyInfo:
        """Deserializes the PolicyInfo from a dictionary."""
        return cls(
            column_mask=_from_dict(d, "column_mask", ColumnMaskOptions),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            deny=_from_dict(d, "deny", DenyOptions),
            except_principals=d.get("except_principals", None),
            for_securable_type=_enum(d, "for_securable_type", SecurableType),
            governed_tags=_repeated_dict(d, "governed_tags", GovernedTagReference),
            grant=_from_dict(d, "grant", GrantOptions),
            id=d.get("id", None),
            match_columns=_repeated_dict(d, "match_columns", MatchColumn),
            name=d.get("name", None),
            on_securable_fullname=d.get("on_securable_fullname", None),
            on_securable_type=_enum(d, "on_securable_type", SecurableType),
            policy_type=_enum(d, "policy_type", PolicyType),
            row_filter=_from_dict(d, "row_filter", RowFilterOptions),
            to_principals=d.get("to_principals", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            when_condition=d.get("when_condition", None),
        )


class PolicyType(Enum):
    POLICY_TYPE_COLUMN_MASK = "POLICY_TYPE_COLUMN_MASK"
    POLICY_TYPE_DENY = "POLICY_TYPE_DENY"
    POLICY_TYPE_GRANT = "POLICY_TYPE_GRANT"
    POLICY_TYPE_ROW_FILTER = "POLICY_TYPE_ROW_FILTER"


@dataclass
class PrimaryKeyConstraint:
    name: str
    """The name of the constraint."""

    child_columns: List[str]
    """Column names for this constraint."""

    rely: Optional[bool] = None
    """True if the constraint is RELY, false or unset if NORELY."""

    timeseries_columns: Optional[List[str]] = None
    """Column names that represent a timeseries."""

    def as_dict(self) -> dict:
        """Serializes the PrimaryKeyConstraint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.child_columns:
            body["child_columns"] = [v for v in self.child_columns]
        if self.name is not None:
            body["name"] = self.name
        if self.rely is not None:
            body["rely"] = self.rely
        if self.timeseries_columns:
            body["timeseries_columns"] = [v for v in self.timeseries_columns]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PrimaryKeyConstraint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.child_columns:
            body["child_columns"] = self.child_columns
        if self.name is not None:
            body["name"] = self.name
        if self.rely is not None:
            body["rely"] = self.rely
        if self.timeseries_columns:
            body["timeseries_columns"] = self.timeseries_columns
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PrimaryKeyConstraint:
        """Deserializes the PrimaryKeyConstraint from a dictionary."""
        return cls(
            child_columns=d.get("child_columns", None),
            name=d.get("name", None),
            rely=d.get("rely", None),
            timeseries_columns=d.get("timeseries_columns", None),
        )


@dataclass
class Principal:
    id: Optional[str] = None
    """Databricks user, group or service principal ID."""

    principal_type: Optional[PrincipalType] = None
    """The type of principal that **id** identifies: a user, a group, or a service principal."""

    def as_dict(self) -> dict:
        """Serializes the Principal into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.id is not None:
            body["id"] = self.id
        if self.principal_type is not None:
            body["principal_type"] = self.principal_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Principal into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.id is not None:
            body["id"] = self.id
        if self.principal_type is not None:
            body["principal_type"] = self.principal_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Principal:
        """Deserializes the Principal from a dictionary."""
        return cls(id=d.get("id", None), principal_type=_enum(d, "principal_type", PrincipalType))


class PrincipalType(Enum):
    GROUP_PRINCIPAL = "GROUP_PRINCIPAL"
    SERVICE_PRINCIPAL = "SERVICE_PRINCIPAL"
    USER_PRINCIPAL = "USER_PRINCIPAL"


class Privilege(Enum):
    ACCESS = "ACCESS"
    ALL_PRIVILEGES = "ALL_PRIVILEGES"
    APPLY_TAG = "APPLY_TAG"
    BROWSE = "BROWSE"
    CREATE = "CREATE"
    CREATE_CATALOG = "CREATE_CATALOG"
    CREATE_CLEAN_ROOM = "CREATE_CLEAN_ROOM"
    CREATE_CONNECTION = "CREATE_CONNECTION"
    CREATE_EXTERNAL_LOCATION = "CREATE_EXTERNAL_LOCATION"
    CREATE_EXTERNAL_TABLE = "CREATE_EXTERNAL_TABLE"
    CREATE_EXTERNAL_VOLUME = "CREATE_EXTERNAL_VOLUME"
    CREATE_FEATURE = "CREATE_FEATURE"
    CREATE_FOREIGN_CATALOG = "CREATE_FOREIGN_CATALOG"
    CREATE_FOREIGN_SECURABLE = "CREATE_FOREIGN_SECURABLE"
    CREATE_FUNCTION = "CREATE_FUNCTION"
    CREATE_MANAGED_STORAGE = "CREATE_MANAGED_STORAGE"
    CREATE_MATERIALIZED_VIEW = "CREATE_MATERIALIZED_VIEW"
    CREATE_MODEL = "CREATE_MODEL"
    CREATE_PROVIDER = "CREATE_PROVIDER"
    CREATE_RECIPIENT = "CREATE_RECIPIENT"
    CREATE_SCHEMA = "CREATE_SCHEMA"
    CREATE_SERVICE_CREDENTIAL = "CREATE_SERVICE_CREDENTIAL"
    CREATE_SHARE = "CREATE_SHARE"
    CREATE_STORAGE_CREDENTIAL = "CREATE_STORAGE_CREDENTIAL"
    CREATE_TABLE = "CREATE_TABLE"
    CREATE_VIEW = "CREATE_VIEW"
    CREATE_VOLUME = "CREATE_VOLUME"
    EXECUTE = "EXECUTE"
    EXECUTE_CLEAN_ROOM_TASK = "EXECUTE_CLEAN_ROOM_TASK"
    EXTERNAL_USE_LOCATION = "EXTERNAL_USE_LOCATION"
    EXTERNAL_USE_SCHEMA = "EXTERNAL_USE_SCHEMA"
    MANAGE = "MANAGE"
    MANAGE_ALLOWLIST = "MANAGE_ALLOWLIST"
    MODIFY = "MODIFY"
    MODIFY_CLEAN_ROOM = "MODIFY_CLEAN_ROOM"
    READ_FEATURE = "READ_FEATURE"
    READ_FILES = "READ_FILES"
    READ_METADATA = "READ_METADATA"
    READ_PRIVATE_FILES = "READ_PRIVATE_FILES"
    READ_VOLUME = "READ_VOLUME"
    REFRESH = "REFRESH"
    SELECT = "SELECT"
    SET_SHARE_PERMISSION = "SET_SHARE_PERMISSION"
    USAGE = "USAGE"
    USE_CATALOG = "USE_CATALOG"
    USE_CONNECTION = "USE_CONNECTION"
    USE_MARKETPLACE_ASSETS = "USE_MARKETPLACE_ASSETS"
    USE_PROVIDER = "USE_PROVIDER"
    USE_RECIPIENT = "USE_RECIPIENT"
    USE_SCHEMA = "USE_SCHEMA"
    USE_SHARE = "USE_SHARE"
    WRITE_FILES = "WRITE_FILES"
    WRITE_PRIVATE_FILES = "WRITE_PRIVATE_FILES"
    WRITE_VOLUME = "WRITE_VOLUME"


@dataclass
class PrivilegeAssignment:
    principal: Optional[str] = None
    """The principal (user email address or group name)."""

    privileges: Optional[List[Privilege]] = None
    """The privileges assigned to the principal."""

    def as_dict(self) -> dict:
        """Serializes the PrivilegeAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.principal is not None:
            body["principal"] = self.principal
        if self.privileges:
            body["privileges"] = [v.value for v in self.privileges]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the PrivilegeAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.principal is not None:
            body["principal"] = self.principal
        if self.privileges:
            body["privileges"] = self.privileges
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> PrivilegeAssignment:
        """Deserializes the PrivilegeAssignment from a dictionary."""
        return cls(principal=d.get("principal", None), privileges=_repeated_enum(d, "privileges", Privilege))


@dataclass
class ProvisioningInfo:
    """Status of an asynchronously provisioned resource."""

    state: Optional[ProvisioningInfoState] = None
    """The provisioning state of the resource."""

    def as_dict(self) -> dict:
        """Serializes the ProvisioningInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.state is not None:
            body["state"] = self.state.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ProvisioningInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ProvisioningInfo:
        """Deserializes the ProvisioningInfo from a dictionary."""
        return cls(state=_enum(d, "state", ProvisioningInfoState))


class ProvisioningInfoState(Enum):
    ACTIVE = "ACTIVE"
    DEGRADED = "DEGRADED"
    DELETING = "DELETING"
    FAILED = "FAILED"
    PROVISIONING = "PROVISIONING"
    UPDATING = "UPDATING"


@dataclass
class ProvisioningStatus:
    """Detailed status of an online table. Shown if the online table is in the
    PROVISIONING_PIPELINE_RESOURCES or the PROVISIONING_INITIAL_SNAPSHOT state."""

    initial_pipeline_sync_progress: Optional[PipelineProgress] = None
    """Details about initial data synchronization. Only populated when in the
    PROVISIONING_INITIAL_SNAPSHOT state."""

    def as_dict(self) -> dict:
        """Serializes the ProvisioningStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.initial_pipeline_sync_progress:
            body["initial_pipeline_sync_progress"] = self.initial_pipeline_sync_progress.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ProvisioningStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.initial_pipeline_sync_progress:
            body["initial_pipeline_sync_progress"] = self.initial_pipeline_sync_progress
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ProvisioningStatus:
        """Deserializes the ProvisioningStatus from a dictionary."""
        return cls(initial_pipeline_sync_progress=_from_dict(d, "initial_pipeline_sync_progress", PipelineProgress))


@dataclass
class QuotaInfo:
    last_refreshed_at: Optional[int] = None
    """The timestamp that indicates when the quota count was last updated."""

    parent_full_name: Optional[str] = None
    """Name of the parent resource. Returns metastore ID if the parent is a metastore."""

    parent_securable_type: Optional[SecurableType] = None
    """The quota parent securable type."""

    quota_count: Optional[int] = None
    """The current usage of the resource quota."""

    quota_limit: Optional[int] = None
    """The current limit of the resource quota."""

    quota_name: Optional[str] = None
    """The name of the quota."""

    def as_dict(self) -> dict:
        """Serializes the QuotaInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.last_refreshed_at is not None:
            body["last_refreshed_at"] = self.last_refreshed_at
        if self.parent_full_name is not None:
            body["parent_full_name"] = self.parent_full_name
        if self.parent_securable_type is not None:
            body["parent_securable_type"] = self.parent_securable_type.value
        if self.quota_count is not None:
            body["quota_count"] = self.quota_count
        if self.quota_limit is not None:
            body["quota_limit"] = self.quota_limit
        if self.quota_name is not None:
            body["quota_name"] = self.quota_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the QuotaInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.last_refreshed_at is not None:
            body["last_refreshed_at"] = self.last_refreshed_at
        if self.parent_full_name is not None:
            body["parent_full_name"] = self.parent_full_name
        if self.parent_securable_type is not None:
            body["parent_securable_type"] = self.parent_securable_type
        if self.quota_count is not None:
            body["quota_count"] = self.quota_count
        if self.quota_limit is not None:
            body["quota_limit"] = self.quota_limit
        if self.quota_name is not None:
            body["quota_name"] = self.quota_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> QuotaInfo:
        """Deserializes the QuotaInfo from a dictionary."""
        return cls(
            last_refreshed_at=_int64(d, "last_refreshed_at"),
            parent_full_name=d.get("parent_full_name", None),
            parent_securable_type=_enum(d, "parent_securable_type", SecurableType),
            quota_count=d.get("quota_count", None),
            quota_limit=d.get("quota_limit", None),
            quota_name=d.get("quota_name", None),
        )


@dataclass
class R2Credentials:
    """R2 temporary credentials for API authentication. Read more at
    https://developers.cloudflare.com/r2/api/s3/tokens/."""

    access_key_id: Optional[str] = None
    """The access key ID that identifies the temporary credentials."""

    secret_access_key: Optional[str] = None
    """The secret access key associated with the access key."""

    session_token: Optional[str] = None
    """The generated JWT that users must pass to use the temporary credentials."""

    def as_dict(self) -> dict:
        """Serializes the R2Credentials into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        if self.session_token is not None:
            body["session_token"] = self.session_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the R2Credentials into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_key_id is not None:
            body["access_key_id"] = self.access_key_id
        if self.secret_access_key is not None:
            body["secret_access_key"] = self.secret_access_key
        if self.session_token is not None:
            body["session_token"] = self.session_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> R2Credentials:
        """Deserializes the R2Credentials from a dictionary."""
        return cls(
            access_key_id=d.get("access_key_id", None),
            secret_access_key=d.get("secret_access_key", None),
            session_token=d.get("session_token", None),
        )


@dataclass
class RateLimit:
    """A rate limit applied to service requests. Leave ``requests`` or ``tokens`` unset to impose no
    limit on that dimension; set a value to cap that dimension within the renewal period."""

    key: RateLimitRateLimitKey
    """Scope of the rate limit. Depending on this value, the limit applies to a principal, the service
    as a whole, or each user by default."""

    renewal_period: RateLimitRateLimitRenewalPeriod
    """Interval after which the request and token counters reset."""

    principal: Optional[str] = None
    """Principal this limit applies to: user email, group name, or service principal application ID.
    Required when ``key`` applies to a user, group, or service principal; otherwise it must be
    unset."""

    requests: Optional[int] = None
    """Maximum requests allowed in one renewal period. Leave unset for no request limit. Set to ``0``
    to deny all requests."""

    tokens: Optional[int] = None
    """Maximum tokens allowed in one renewal period. Leave unset for no token limit. Set to ``0`` to
    deny all requests."""

    def as_dict(self) -> dict:
        """Serializes the RateLimit into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key.value
        if self.principal is not None:
            body["principal"] = self.principal
        if self.renewal_period is not None:
            body["renewal_period"] = self.renewal_period.value
        if self.requests is not None:
            body["requests"] = self.requests
        if self.tokens is not None:
            body["tokens"] = self.tokens
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RateLimit into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.principal is not None:
            body["principal"] = self.principal
        if self.renewal_period is not None:
            body["renewal_period"] = self.renewal_period
        if self.requests is not None:
            body["requests"] = self.requests
        if self.tokens is not None:
            body["tokens"] = self.tokens
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RateLimit:
        """Deserializes the RateLimit from a dictionary."""
        return cls(
            key=_enum(d, "key", RateLimitRateLimitKey),
            principal=d.get("principal", None),
            renewal_period=_enum(d, "renewal_period", RateLimitRateLimitRenewalPeriod),
            requests=_int64(d, "requests"),
            tokens=_int64(d, "tokens"),
        )


class RateLimitRateLimitKey(Enum):
    """Scope key for a rate limit."""

    RATE_LIMIT_KEY_SERVICE = "RATE_LIMIT_KEY_SERVICE"
    RATE_LIMIT_KEY_SERVICE_PRINCIPAL = "RATE_LIMIT_KEY_SERVICE_PRINCIPAL"
    RATE_LIMIT_KEY_USER = "RATE_LIMIT_KEY_USER"
    RATE_LIMIT_KEY_USER_DEFAULT = "RATE_LIMIT_KEY_USER_DEFAULT"
    RATE_LIMIT_KEY_USER_GROUP = "RATE_LIMIT_KEY_USER_GROUP"


class RateLimitRateLimitRenewalPeriod(Enum):
    """Renewal period for a rate limit."""

    RATE_LIMIT_RENEWAL_PERIOD_HOUR = "RATE_LIMIT_RENEWAL_PERIOD_HOUR"
    RATE_LIMIT_RENEWAL_PERIOD_MINUTE = "RATE_LIMIT_RENEWAL_PERIOD_MINUTE"


@dataclass
class RegenerateDashboardResponse:
    dashboard_id: Optional[str] = None

    parent_folder: Optional[str] = None
    """Parent folder is equivalent to {assets_dir}/{tableName}"""

    def as_dict(self) -> dict:
        """Serializes the RegenerateDashboardResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.parent_folder is not None:
            body["parent_folder"] = self.parent_folder
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegenerateDashboardResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dashboard_id is not None:
            body["dashboard_id"] = self.dashboard_id
        if self.parent_folder is not None:
            body["parent_folder"] = self.parent_folder
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegenerateDashboardResponse:
        """Deserializes the RegenerateDashboardResponse from a dictionary."""
        return cls(dashboard_id=d.get("dashboard_id", None), parent_folder=d.get("parent_folder", None))


@dataclass
class RegisteredModelAlias:
    alias_name: Optional[str] = None
    """Name of the alias, e.g. 'champion' or 'latest_stable'"""

    catalog_name: Optional[str] = None
    """The name of the catalog containing the model version"""

    id: Optional[str] = None
    """The unique identifier of the alias"""

    model_name: Optional[str] = None
    """The name of the parent registered model of the model version, relative to parent schema"""

    schema_name: Optional[str] = None
    """The name of the schema containing the model version, relative to parent catalog"""

    version_num: Optional[int] = None
    """Integer version number of the model version to which this alias points."""

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelAlias into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.alias_name is not None:
            body["alias_name"] = self.alias_name
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.id is not None:
            body["id"] = self.id
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.version_num is not None:
            body["version_num"] = self.version_num
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegisteredModelAlias into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.alias_name is not None:
            body["alias_name"] = self.alias_name
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.id is not None:
            body["id"] = self.id
        if self.model_name is not None:
            body["model_name"] = self.model_name
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.version_num is not None:
            body["version_num"] = self.version_num
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelAlias:
        """Deserializes the RegisteredModelAlias from a dictionary."""
        return cls(
            alias_name=d.get("alias_name", None),
            catalog_name=d.get("catalog_name", None),
            id=d.get("id", None),
            model_name=d.get("model_name", None),
            schema_name=d.get("schema_name", None),
            version_num=d.get("version_num", None),
        )


@dataclass
class RegisteredModelInfo:
    aliases: Optional[List[RegisteredModelAlias]] = None
    """List of aliases associated with the registered model"""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_name: Optional[str] = None
    """The name of the catalog where the schema and the registered model reside"""

    comment: Optional[str] = None
    """The comment attached to the registered model"""

    created_at: Optional[int] = None
    """Creation timestamp of the registered model in milliseconds since the Unix epoch"""

    created_by: Optional[str] = None
    """The identifier of the user who created the registered model"""

    full_name: Optional[str] = None
    """The three-level (fully qualified) name of the registered model"""

    metastore_id: Optional[str] = None
    """The unique identifier of the metastore"""

    name: Optional[str] = None
    """The name of the registered model"""

    owner: Optional[str] = None
    """The identifier of the user who owns the registered model"""

    schema_name: Optional[str] = None
    """The name of the schema where the registered model resides"""

    storage_location: Optional[str] = None
    """The storage location on the cloud under which model version data files are stored"""

    updated_at: Optional[int] = None
    """Last-update timestamp of the registered model in milliseconds since the Unix epoch"""

    updated_by: Optional[str] = None
    """The identifier of the user who updated the registered model last time"""

    def as_dict(self) -> dict:
        """Serializes the RegisteredModelInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aliases:
            body["aliases"] = [v.as_dict() for v in self.aliases]
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RegisteredModelInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aliases:
            body["aliases"] = self.aliases
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RegisteredModelInfo:
        """Deserializes the RegisteredModelInfo from a dictionary."""
        return cls(
            aliases=_repeated_dict(d, "aliases", RegisteredModelAlias),
            browse_only=d.get("browse_only", None),
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            schema_name=d.get("schema_name", None),
            storage_location=d.get("storage_location", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class RowFilterOptions:
    function_name: str
    """The fully qualified name of the row filter function. The function is called on each row of the
    target table. It should return a boolean value indicating whether the row should be visible to
    the user. Required on create and update."""

    using: Optional[List[FunctionArgument]] = None
    """Optional list of column aliases or constant literals to be passed as arguments to the row filter
    function. The type of each column should match the positional argument of the row filter
    function."""

    def as_dict(self) -> dict:
        """Serializes the RowFilterOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.using:
            body["using"] = [v.as_dict() for v in self.using]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the RowFilterOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.using:
            body["using"] = self.using
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> RowFilterOptions:
        """Deserializes the RowFilterOptions from a dictionary."""
        return cls(function_name=d.get("function_name", None), using=_repeated_dict(d, "using", FunctionArgument))


@dataclass
class SchemaInfo:
    """A schema (also called a database) is the second layer of Unity Catalog's three-level namespace
    and groups the tables, views, volumes, models, and functions under its parent catalog. Managed
    tables and volumes in the schema are stored under the schema's storage root when it has one, and
    otherwise under the storage of the parent catalog or the metastore."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_name: Optional[str] = None
    """Name of parent catalog."""

    catalog_type: Optional[CatalogType] = None
    """The type of the parent catalog, which the server copies from the catalog."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    created_at: Optional[int] = None
    """Time at which this schema was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of schema creator."""

    custom_max_retention_hours: Optional[int] = None
    """Dropped objects in the schema remain recoverable for this number of hours before they are
    permanently purged. The value must be 0 or within the range allowed for the metastore. Schemas
    that do not set their own value inherit the parent catalog's value."""

    effective_predictive_optimization_flag: Optional[EffectivePredictiveOptimizationFlag] = None
    """Indicates the predictive optimization setting that is in effect for the schema once inherited
    values are resolved."""

    enable_predictive_optimization: Optional[EnablePredictiveOptimization] = None
    """Whether predictive optimization is enabled for this schema and the objects under it. Valid
    values are ENABLE, DISABLE, and INHERIT, where INHERIT applies the parent catalog's setting. New
    schemas start as INHERIT. It cannot be set when creating a schema; use the update method
    instead."""

    full_name: Optional[str] = None
    """Full name of schema, in form of **catalog_name**.**schema_name**."""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    name: Optional[str] = None
    """Name of schema, relative to parent catalog."""

    owner: Optional[str] = None
    """The user or group that owns the schema. The creator becomes the owner, and the owner can be
    changed only through the update method."""

    properties: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    schema_id: Optional[str] = None
    """The unique identifier (UUID) that the server assigns to the schema when it is created."""

    storage_location: Optional[str] = None
    """The server derives this full storage location URL for managed tables and volumes within the
    schema from storage_root and the schema ID. It is absent when the schema has no storage root of
    its own."""

    storage_root: Optional[str] = None
    """Managed tables and volumes in the schema are stored under this storage root URL. The path must
    be inside an external location on which the caller has the CREATE MANAGED STORAGE privilege. If
    omitted, managed data is stored under the parent catalog's storage root, or under the
    metastore's root storage location when the catalog has none. Schemas in Delta Sharing catalogs
    cannot have a storage root, and schemas in a federated Hive metastore catalog must set one."""

    updated_at: Optional[int] = None
    """Time at which this schema was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified schema."""

    def as_dict(self) -> dict:
        """Serializes the SchemaInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.catalog_type is not None:
            body["catalog_type"] = self.catalog_type.value
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = self.custom_max_retention_hours
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag.as_dict()
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization.value
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.schema_id is not None:
            body["schema_id"] = self.schema_id
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SchemaInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.catalog_type is not None:
            body["catalog_type"] = self.catalog_type
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = self.custom_max_retention_hours
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.properties:
            body["properties"] = self.properties
        if self.schema_id is not None:
            body["schema_id"] = self.schema_id
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.storage_root is not None:
            body["storage_root"] = self.storage_root
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SchemaInfo:
        """Deserializes the SchemaInfo from a dictionary."""
        return cls(
            browse_only=d.get("browse_only", None),
            catalog_name=d.get("catalog_name", None),
            catalog_type=_enum(d, "catalog_type", CatalogType),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            custom_max_retention_hours=_int64(d, "custom_max_retention_hours"),
            effective_predictive_optimization_flag=_from_dict(
                d, "effective_predictive_optimization_flag", EffectivePredictiveOptimizationFlag
            ),
            enable_predictive_optimization=_enum(d, "enable_predictive_optimization", EnablePredictiveOptimization),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            properties=d.get("properties", None),
            schema_id=d.get("schema_id", None),
            storage_location=d.get("storage_location", None),
            storage_root=d.get("storage_root", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
        )


@dataclass
class Secret:
    """A secret stored in Unity Catalog. Secrets are three-level namespace objects
    (catalog.schema.secret) that securely store sensitive credential data such as passwords, tokens,
    and keys."""

    name: str
    """The name of the secret, relative to its parent schema."""

    catalog_name: str
    """The name of the catalog where the schema and the secret reside."""

    schema_name: str
    """The name of the schema where the secret resides."""

    value: str
    """The secret value to store, such as a password, token, or key. It is never returned in responses.
    To read it, call GetSecret with **include_value** set to true and use the **effective_value**
    field. The maximum size is 60 KiB before encryption."""

    comment: Optional[str] = None
    """User-provided free-form text description of the secret."""

    create_time: Optional[Timestamp] = None
    """The time at which this secret was created."""

    created_by: Optional[str] = None
    """The principal that created the secret."""

    effective_owner: Optional[str] = None
    """The effective owner of the secret, which may differ from the directly-set **owner** due to
    inheritance."""

    effective_value: Optional[str] = None
    """The secret value. Only populated in responses when you have the **READ_SECRET** privilege and
    **include_value** is set to true in the request. The maximum size is 60 KiB."""

    expire_time: Optional[Timestamp] = None
    """User-provided expiration time of the secret. This field indicates when the secret should no
    longer be used and may be displayed as a warning in the UI. It is purely informational and does
    not trigger any automatic actions or affect the secret's lifecycle."""

    full_name: Optional[str] = None
    """The three-level (fully qualified) name of the secret, in the form of
    **catalog_name.schema_name.secret_name**."""

    metastore_id: Optional[str] = None
    """Unique identifier of the metastore hosting the secret."""

    owner: Optional[str] = None
    """The owner of the secret. It cannot be set when creating a secret and defaults to the creating
    principal. Set it in UpdateSecret to transfer ownership of the secret to another principal."""

    update_time: Optional[Timestamp] = None
    """The time at which this secret was last updated."""

    updated_by: Optional[str] = None
    """The principal that last updated the secret."""

    def as_dict(self) -> dict:
        """Serializes the Secret into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.effective_value is not None:
            body["effective_value"] = self.effective_value
        if self.expire_time is not None:
            body["expire_time"] = self.expire_time.ToJsonString()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Secret into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.effective_value is not None:
            body["effective_value"] = self.effective_value
        if self.expire_time is not None:
            body["expire_time"] = self.expire_time
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Secret:
        """Deserializes the Secret from a dictionary."""
        return cls(
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            effective_owner=d.get("effective_owner", None),
            effective_value=d.get("effective_value", None),
            expire_time=_timestamp(d, "expire_time"),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            schema_name=d.get("schema_name", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
            value=d.get("value", None),
        )


@dataclass
class Securable:
    """Generic definition of a securable, which is uniquely defined in a metastore by its type and full
    name."""

    full_name: Optional[str] = None
    """Required. The full name of the catalog/schema/table. Optional if resource_name is present."""

    provider_share: Optional[str] = None
    """Optional. The name of the Share object that contains the securable when the securable is getting
    shared in D2D Delta Sharing."""

    type: Optional[SecurableType] = None
    """Required. The type of securable (catalog/schema/table). Optional if resource_name is present."""

    def as_dict(self) -> dict:
        """Serializes the Securable into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.provider_share is not None:
            body["provider_share"] = self.provider_share
        if self.type is not None:
            body["type"] = self.type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Securable into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.provider_share is not None:
            body["provider_share"] = self.provider_share
        if self.type is not None:
            body["type"] = self.type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Securable:
        """Deserializes the Securable from a dictionary."""
        return cls(
            full_name=d.get("full_name", None),
            provider_share=d.get("provider_share", None),
            type=_enum(d, "type", SecurableType),
        )


class SecurableKind(Enum):
    TABLE_DB_STORAGE = "TABLE_DB_STORAGE"
    TABLE_DELTA = "TABLE_DELTA"
    TABLE_DELTASHARING = "TABLE_DELTASHARING"
    TABLE_DELTASHARING_MUTABLE = "TABLE_DELTASHARING_MUTABLE"
    TABLE_DELTASHARING_OPEN_DIR_BASED = "TABLE_DELTASHARING_OPEN_DIR_BASED"
    TABLE_DELTA_EXTERNAL = "TABLE_DELTA_EXTERNAL"
    TABLE_DELTA_ICEBERG_DELTASHARING = "TABLE_DELTA_ICEBERG_DELTASHARING"
    TABLE_DELTA_ICEBERG_MANAGED = "TABLE_DELTA_ICEBERG_MANAGED"
    TABLE_DELTA_UNIFORM_HUDI_EXTERNAL = "TABLE_DELTA_UNIFORM_HUDI_EXTERNAL"
    TABLE_DELTA_UNIFORM_ICEBERG_EXTERNAL = "TABLE_DELTA_UNIFORM_ICEBERG_EXTERNAL"
    TABLE_DELTA_UNIFORM_ICEBERG_EXTERNAL_DELTASHARING = "TABLE_DELTA_UNIFORM_ICEBERG_EXTERNAL_DELTASHARING"
    TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_DELTASHARING = "TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_DELTASHARING"
    TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_HIVE_METASTORE_EXTERNAL = (
        "TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_HIVE_METASTORE_EXTERNAL"
    )
    TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_HIVE_METASTORE_MANAGED = (
        "TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_HIVE_METASTORE_MANAGED"
    )
    TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_SNOWFLAKE = "TABLE_DELTA_UNIFORM_ICEBERG_FOREIGN_SNOWFLAKE"
    TABLE_EXTERNAL = "TABLE_EXTERNAL"
    TABLE_FEATURE_STORE = "TABLE_FEATURE_STORE"
    TABLE_FEATURE_STORE_EXTERNAL = "TABLE_FEATURE_STORE_EXTERNAL"
    TABLE_FOREIGN_BIGQUERY = "TABLE_FOREIGN_BIGQUERY"
    TABLE_FOREIGN_DATABRICKS = "TABLE_FOREIGN_DATABRICKS"
    TABLE_FOREIGN_DELTASHARING = "TABLE_FOREIGN_DELTASHARING"
    TABLE_FOREIGN_DELTA_DELTASHARING = "TABLE_FOREIGN_DELTA_DELTASHARING"
    TABLE_FOREIGN_HIVE_METASTORE = "TABLE_FOREIGN_HIVE_METASTORE"
    TABLE_FOREIGN_HIVE_METASTORE_DBFS_EXTERNAL = "TABLE_FOREIGN_HIVE_METASTORE_DBFS_EXTERNAL"
    TABLE_FOREIGN_HIVE_METASTORE_DBFS_MANAGED = "TABLE_FOREIGN_HIVE_METASTORE_DBFS_MANAGED"
    TABLE_FOREIGN_HIVE_METASTORE_DBFS_SHALLOW_CLONE_EXTERNAL = (
        "TABLE_FOREIGN_HIVE_METASTORE_DBFS_SHALLOW_CLONE_EXTERNAL"
    )
    TABLE_FOREIGN_HIVE_METASTORE_DBFS_SHALLOW_CLONE_MANAGED = "TABLE_FOREIGN_HIVE_METASTORE_DBFS_SHALLOW_CLONE_MANAGED"
    TABLE_FOREIGN_HIVE_METASTORE_DBFS_VIEW = "TABLE_FOREIGN_HIVE_METASTORE_DBFS_VIEW"
    TABLE_FOREIGN_HIVE_METASTORE_EXTERNAL = "TABLE_FOREIGN_HIVE_METASTORE_EXTERNAL"
    TABLE_FOREIGN_HIVE_METASTORE_MANAGED = "TABLE_FOREIGN_HIVE_METASTORE_MANAGED"
    TABLE_FOREIGN_HIVE_METASTORE_SHALLOW_CLONE_EXTERNAL = "TABLE_FOREIGN_HIVE_METASTORE_SHALLOW_CLONE_EXTERNAL"
    TABLE_FOREIGN_HIVE_METASTORE_SHALLOW_CLONE_MANAGED = "TABLE_FOREIGN_HIVE_METASTORE_SHALLOW_CLONE_MANAGED"
    TABLE_FOREIGN_HIVE_METASTORE_VIEW = "TABLE_FOREIGN_HIVE_METASTORE_VIEW"
    TABLE_FOREIGN_MONGODB = "TABLE_FOREIGN_MONGODB"
    TABLE_FOREIGN_MYSQL = "TABLE_FOREIGN_MYSQL"
    TABLE_FOREIGN_NETSUITE = "TABLE_FOREIGN_NETSUITE"
    TABLE_FOREIGN_ORACLE = "TABLE_FOREIGN_ORACLE"
    TABLE_FOREIGN_POSTGRESQL = "TABLE_FOREIGN_POSTGRESQL"
    TABLE_FOREIGN_REDSHIFT = "TABLE_FOREIGN_REDSHIFT"
    TABLE_FOREIGN_SALESFORCE = "TABLE_FOREIGN_SALESFORCE"
    TABLE_FOREIGN_SALESFORCE_DATA_CLOUD = "TABLE_FOREIGN_SALESFORCE_DATA_CLOUD"
    TABLE_FOREIGN_SALESFORCE_DATA_CLOUD_FILE_SHARING = "TABLE_FOREIGN_SALESFORCE_DATA_CLOUD_FILE_SHARING"
    TABLE_FOREIGN_SALESFORCE_DATA_CLOUD_FILE_SHARING_VIEW = "TABLE_FOREIGN_SALESFORCE_DATA_CLOUD_FILE_SHARING_VIEW"
    TABLE_FOREIGN_SNOWFLAKE = "TABLE_FOREIGN_SNOWFLAKE"
    TABLE_FOREIGN_SQLDW = "TABLE_FOREIGN_SQLDW"
    TABLE_FOREIGN_SQLSERVER = "TABLE_FOREIGN_SQLSERVER"
    TABLE_FOREIGN_TERADATA = "TABLE_FOREIGN_TERADATA"
    TABLE_FOREIGN_WORKDAY_RAAS = "TABLE_FOREIGN_WORKDAY_RAAS"
    TABLE_ICEBERG_UNIFORM_MANAGED = "TABLE_ICEBERG_UNIFORM_MANAGED"
    TABLE_INTERNAL = "TABLE_INTERNAL"
    TABLE_MANAGED_POSTGRESQL = "TABLE_MANAGED_POSTGRESQL"
    TABLE_MATERIALIZED_VIEW = "TABLE_MATERIALIZED_VIEW"
    TABLE_MATERIALIZED_VIEW_DELTASHARING = "TABLE_MATERIALIZED_VIEW_DELTASHARING"
    TABLE_METRIC_VIEW = "TABLE_METRIC_VIEW"
    TABLE_METRIC_VIEW_DELTASHARING = "TABLE_METRIC_VIEW_DELTASHARING"
    TABLE_ONLINE_VECTOR_INDEX_DIRECT = "TABLE_ONLINE_VECTOR_INDEX_DIRECT"
    TABLE_ONLINE_VECTOR_INDEX_REPLICA = "TABLE_ONLINE_VECTOR_INDEX_REPLICA"
    TABLE_ONLINE_VIEW = "TABLE_ONLINE_VIEW"
    TABLE_STANDARD = "TABLE_STANDARD"
    TABLE_STREAMING_LIVE_TABLE = "TABLE_STREAMING_LIVE_TABLE"
    TABLE_STREAMING_LIVE_TABLE_DELTASHARING = "TABLE_STREAMING_LIVE_TABLE_DELTASHARING"
    TABLE_SYSTEM = "TABLE_SYSTEM"
    TABLE_SYSTEM_DELTASHARING = "TABLE_SYSTEM_DELTASHARING"
    TABLE_VIEW = "TABLE_VIEW"
    TABLE_VIEW_DELTASHARING = "TABLE_VIEW_DELTASHARING"


@dataclass
class SecurableKindManifest:
    """Manifest of a specific securable kind, or of an Atlas-native securable type, which has no kinds."""

    assignable_privileges: Optional[List[str]] = None
    """Privileges that can be assigned to the securable."""

    capabilities: Optional[List[str]] = None
    """A list of capabilities in the securable kind."""

    options: Optional[List[OptionSpec]] = None
    """Detailed specs of allowed options."""

    securable_kind: Optional[SecurableKind] = None
    """Securable kind to get manifest of. Unset for Atlas-native securable types."""

    securable_type: Optional[SecurableType] = None
    """Securable Type of the kind."""

    def as_dict(self) -> dict:
        """Serializes the SecurableKindManifest into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.assignable_privileges:
            body["assignable_privileges"] = [v for v in self.assignable_privileges]
        if self.capabilities:
            body["capabilities"] = [v for v in self.capabilities]
        if self.options:
            body["options"] = [v.as_dict() for v in self.options]
        if self.securable_kind is not None:
            body["securable_kind"] = self.securable_kind.value
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SecurableKindManifest into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.assignable_privileges:
            body["assignable_privileges"] = self.assignable_privileges
        if self.capabilities:
            body["capabilities"] = self.capabilities
        if self.options:
            body["options"] = self.options
        if self.securable_kind is not None:
            body["securable_kind"] = self.securable_kind
        if self.securable_type is not None:
            body["securable_type"] = self.securable_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SecurableKindManifest:
        """Deserializes the SecurableKindManifest from a dictionary."""
        return cls(
            assignable_privileges=d.get("assignable_privileges", None),
            capabilities=d.get("capabilities", None),
            options=_repeated_dict(d, "options", OptionSpec),
            securable_kind=_enum(d, "securable_kind", SecurableKind),
            securable_type=_enum(d, "securable_type", SecurableType),
        )


@dataclass
class SecurablePermissions:
    permissions: Optional[List[str]] = None
    """List of requested Unity Catalog permissions."""

    securable: Optional[Securable] = None
    """The securable on which the permissions are requested."""

    def as_dict(self) -> dict:
        """Serializes the SecurablePermissions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.permissions:
            body["permissions"] = [v for v in self.permissions]
        if self.securable:
            body["securable"] = self.securable.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SecurablePermissions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.permissions:
            body["permissions"] = self.permissions
        if self.securable:
            body["securable"] = self.securable
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SecurablePermissions:
        """Deserializes the SecurablePermissions from a dictionary."""
        return cls(permissions=d.get("permissions", None), securable=_from_dict(d, "securable", Securable))


class SecurableType(Enum):
    """The type of Unity Catalog securable."""

    AGENT_SERVICE = "AGENT_SERVICE"
    CATALOG = "CATALOG"
    CLEAN_ROOM = "CLEAN_ROOM"
    CONNECTION = "CONNECTION"
    CREDENTIAL = "CREDENTIAL"
    EXTERNAL_LOCATION = "EXTERNAL_LOCATION"
    EXTERNAL_METADATA = "EXTERNAL_METADATA"
    FEATURE = "FEATURE"
    FUNCTION = "FUNCTION"
    MCP_SERVICE = "MCP_SERVICE"
    METASTORE = "METASTORE"
    MODEL = "MODEL"
    MODEL_PROVIDER_SERVICE = "MODEL_PROVIDER_SERVICE"
    MODEL_SERVICE = "MODEL_SERVICE"
    PIPELINE = "PIPELINE"
    PROVIDER = "PROVIDER"
    RECIPIENT = "RECIPIENT"
    SCHEMA = "SCHEMA"
    SHARE = "SHARE"
    SKILL = "SKILL"
    STAGING_TABLE = "STAGING_TABLE"
    STORAGE_CREDENTIAL = "STORAGE_CREDENTIAL"
    TABLE = "TABLE"
    VOLUME = "VOLUME"


@dataclass
class Skill:
    """A Skill is an agentskills.io bundle registered in Unity Catalog. Clients transfer bundle bytes
    through the Files API. FinalizeSkill reads the uploaded SKILL.md and projects its frontmatter
    onto the Skill metadata."""

    bundle_name: Optional[str] = None
    """Name from the most recently successfully finalized SKILL.md. It may differ from the final
    component of the Skill resource name. Unset until FinalizeSkill succeeds."""

    comment: Optional[str] = None
    """User-provided comment for the skill, which you can change with UpdateSkill. It is separate from
    ``description``, which the server reads from the SKILL.md frontmatter, and it is preserved
    across bundle re-uploads and FinalizeSkill. When ``comment`` is in the update mask, omitting it
    clears the field, while an explicitly empty string is retained."""

    create_time: Optional[Timestamp] = None
    """Time the skill was created."""

    created_by: Optional[str] = None
    """Username or service principal application ID of the principal that created the skill."""

    description: Optional[str] = None
    """Description from the most recently successfully finalized SKILL.md. Unset until FinalizeSkill
    succeeds."""

    effective_owner: Optional[str] = None
    """Username, group name, or service principal application ID of the skill owner."""

    etag: Optional[str] = None
    """Optimistic concurrency token returned on every read. To make an Update or Delete conditional,
    pass the last-read value in that request's ``etag`` field. In REST responses, this value is a
    base64 string; URL-encode it when setting the ``etag`` query parameter."""

    finalize_time: Optional[Timestamp] = None
    """Time of the most recent successful FinalizeSkill. Unset until one succeeds."""

    metastore_id: Optional[str] = None
    """Unique identifier of the metastore that contains the skill."""

    name: Optional[str] = None
    """Resource name of the skill. Format: ``skills/{catalog}.{schema}.{skill}``. Each ``{...}``
    component is capped at 255 characters individually. The server derives the name on Create from
    ``parent`` and ``skill_id``; it is required and immutable on Update, Get, and Delete."""

    update_time: Optional[Timestamp] = None
    """Time of the most recent Skill metadata mutation. Uploading bundle files alone does not change
    this value."""

    updated_by: Optional[str] = None
    """Username or service principal application ID of the principal that last updated the skill."""

    def as_dict(self) -> dict:
        """Serializes the Skill into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bundle_name is not None:
            body["bundle_name"] = self.bundle_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.finalize_time is not None:
            body["finalize_time"] = self.finalize_time.ToJsonString()
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time.ToJsonString()
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Skill into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bundle_name is not None:
            body["bundle_name"] = self.bundle_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.description is not None:
            body["description"] = self.description
        if self.effective_owner is not None:
            body["effective_owner"] = self.effective_owner
        if self.etag is not None:
            body["etag"] = self.etag
        if self.finalize_time is not None:
            body["finalize_time"] = self.finalize_time
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.update_time is not None:
            body["update_time"] = self.update_time
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Skill:
        """Deserializes the Skill from a dictionary."""
        return cls(
            bundle_name=d.get("bundle_name", None),
            comment=d.get("comment", None),
            create_time=_timestamp(d, "create_time"),
            created_by=d.get("created_by", None),
            description=d.get("description", None),
            effective_owner=d.get("effective_owner", None),
            etag=d.get("etag", None),
            finalize_time=_timestamp(d, "finalize_time"),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            update_time=_timestamp(d, "update_time"),
            updated_by=d.get("updated_by", None),
        )


class SpecialDestination(Enum):
    SPECIAL_DESTINATION_CATALOG_OWNER = "SPECIAL_DESTINATION_CATALOG_OWNER"
    SPECIAL_DESTINATION_CONNECTION_OWNER = "SPECIAL_DESTINATION_CONNECTION_OWNER"
    SPECIAL_DESTINATION_CREDENTIAL_OWNER = "SPECIAL_DESTINATION_CREDENTIAL_OWNER"
    SPECIAL_DESTINATION_EXTERNAL_LOCATION_OWNER = "SPECIAL_DESTINATION_EXTERNAL_LOCATION_OWNER"
    SPECIAL_DESTINATION_FUNCTION_OWNER = "SPECIAL_DESTINATION_FUNCTION_OWNER"
    SPECIAL_DESTINATION_METASTORE_OWNER = "SPECIAL_DESTINATION_METASTORE_OWNER"
    SPECIAL_DESTINATION_REGISTERED_MODEL_OWNER = "SPECIAL_DESTINATION_REGISTERED_MODEL_OWNER"
    SPECIAL_DESTINATION_SCHEMA_OWNER = "SPECIAL_DESTINATION_SCHEMA_OWNER"
    SPECIAL_DESTINATION_TABLE_OWNER = "SPECIAL_DESTINATION_TABLE_OWNER"
    SPECIAL_DESTINATION_VOLUME_OWNER = "SPECIAL_DESTINATION_VOLUME_OWNER"


@dataclass
class SseEncryptionDetails:
    """Server-Side Encryption properties for clients communicating with AWS s3."""

    algorithm: Optional[SseEncryptionDetailsAlgorithm] = None
    """Sets the value of the 'x-amz-server-side-encryption' header in S3 request."""

    aws_kms_key_arn: Optional[str] = None
    """Optional. The ARN of the SSE-KMS key used with the S3 location, when algorithm = "SSE-KMS". Sets
    the value of the 'x-amz-server-side-encryption-aws-kms-key-id' header."""

    def as_dict(self) -> dict:
        """Serializes the SseEncryptionDetails into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.algorithm is not None:
            body["algorithm"] = self.algorithm.value
        if self.aws_kms_key_arn is not None:
            body["aws_kms_key_arn"] = self.aws_kms_key_arn
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SseEncryptionDetails into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.algorithm is not None:
            body["algorithm"] = self.algorithm
        if self.aws_kms_key_arn is not None:
            body["aws_kms_key_arn"] = self.aws_kms_key_arn
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SseEncryptionDetails:
        """Deserializes the SseEncryptionDetails from a dictionary."""
        return cls(
            algorithm=_enum(d, "algorithm", SseEncryptionDetailsAlgorithm),
            aws_kms_key_arn=d.get("aws_kms_key_arn", None),
        )


class SseEncryptionDetailsAlgorithm(Enum):
    AWS_SSE_KMS = "AWS_SSE_KMS"
    AWS_SSE_S3 = "AWS_SSE_S3"


@dataclass
class StorageCredentialInfo:
    """A storage credential represents an authentication and authorization mechanism for accessing data
    stored on your cloud tenant. It holds exactly one cloud credential, for example an AWS IAM role,
    an Azure managed identity or service principal, or a GCP service account. Only the field for the
    selected credential type is set in requests and responses."""

    aws_iam_role: Optional[AwsIamRoleResponse] = None
    """The AWS IAM role configuration."""

    azure_managed_identity: Optional[AzureManagedIdentityResponse] = None
    """The Azure managed identity configuration."""

    azure_service_principal: Optional[AzureServicePrincipal] = None
    """The Azure service principal configuration."""

    cloudflare_api_token: Optional[CloudflareApiToken] = None
    """The Cloudflare API token configuration."""

    comment: Optional[str] = None
    """Comment associated with the credential."""

    created_at: Optional[int] = None
    """Time at which this credential was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of credential creator."""

    databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountResponse] = None
    """The Databricks managed GCP service account configuration."""

    full_name: Optional[str] = None
    """The full name of the credential."""

    id: Optional[str] = None
    """The unique identifier of the credential."""

    isolation_mode: Optional[IsolationMode] = None
    """Whether the current securable is accessible from all workspaces or a specific set of workspaces."""

    metastore_id: Optional[str] = None
    """Unique identifier of the parent metastore."""

    name: Optional[str] = None
    """The credential name. The name must be unique among storage and service credentials within the
    metastore."""

    owner: Optional[str] = None
    """Username of current owner of credential."""

    read_only: Optional[bool] = None
    """Whether the credential is usable only for read operations. Only applicable when purpose is
    **STORAGE**."""

    updated_at: Optional[int] = None
    """Time at which this credential was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the credential."""

    used_for_managed_storage: Optional[bool] = None
    """Whether this credential is the current metastore's root storage credential. Only applicable when
    purpose is **STORAGE**."""

    def as_dict(self) -> dict:
        """Serializes the StorageCredentialInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role.as_dict()
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity.as_dict()
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal.as_dict()
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account.as_dict()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.id is not None:
            body["id"] = self.id
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode.value
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.used_for_managed_storage is not None:
            body["used_for_managed_storage"] = self.used_for_managed_storage
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the StorageCredentialInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.id is not None:
            body["id"] = self.id
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.used_for_managed_storage is not None:
            body["used_for_managed_storage"] = self.used_for_managed_storage
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> StorageCredentialInfo:
        """Deserializes the StorageCredentialInfo from a dictionary."""
        return cls(
            aws_iam_role=_from_dict(d, "aws_iam_role", AwsIamRoleResponse),
            azure_managed_identity=_from_dict(d, "azure_managed_identity", AzureManagedIdentityResponse),
            azure_service_principal=_from_dict(d, "azure_service_principal", AzureServicePrincipal),
            cloudflare_api_token=_from_dict(d, "cloudflare_api_token", CloudflareApiToken),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            databricks_gcp_service_account=_from_dict(
                d, "databricks_gcp_service_account", DatabricksGcpServiceAccountResponse
            ),
            full_name=d.get("full_name", None),
            id=d.get("id", None),
            isolation_mode=_enum(d, "isolation_mode", IsolationMode),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            read_only=d.get("read_only", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            used_for_managed_storage=d.get("used_for_managed_storage", None),
        )


@dataclass
class SystemSchemaInfo:
    """A system schema of a metastore, with its current enablement state. System schemas hold
    Databricks-provided system tables, such as audit logs and billing usage. They live in the
    ``system`` catalog unless they are enabled in another supported catalog. See
    https://docs.databricks.com/aws/en/admin/system-tables/."""

    schema: str
    """Name of the system schema, without the catalog prefix."""

    state: str
    """The current enablement state of the system schema. Possible values are ``AVAILABLE`` (the schema
    can be enabled), ``ENABLE_INITIALIZED`` (enablement is in progress), ``ENABLE_COMPLETED`` (the
    schema is enabled), ``DISABLE_INITIALIZED`` (disablement is in progress), ``UNAVAILABLE`` (the
    schema cannot be enabled at the moment) and ``MANAGED`` (Databricks enables the schema
    automatically)."""

    def as_dict(self) -> dict:
        """Serializes the SystemSchemaInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.schema is not None:
            body["schema"] = self.schema
        if self.state is not None:
            body["state"] = self.state
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the SystemSchemaInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.schema is not None:
            body["schema"] = self.schema
        if self.state is not None:
            body["state"] = self.state
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> SystemSchemaInfo:
        """Deserializes the SystemSchemaInfo from a dictionary."""
        return cls(schema=d.get("schema", None), state=d.get("state", None))


class SystemType(Enum):
    AMAZON_REDSHIFT = "AMAZON_REDSHIFT"
    AZURE_SYNAPSE = "AZURE_SYNAPSE"
    CONFLUENT = "CONFLUENT"
    DATABRICKS = "DATABRICKS"
    GOOGLE_BIGQUERY = "GOOGLE_BIGQUERY"
    KAFKA = "KAFKA"
    LOOKER = "LOOKER"
    MICROSOFT_FABRIC = "MICROSOFT_FABRIC"
    MICROSOFT_SQL_SERVER = "MICROSOFT_SQL_SERVER"
    MONGODB = "MONGODB"
    MYSQL = "MYSQL"
    ORACLE = "ORACLE"
    OTHER = "OTHER"
    POSTGRESQL = "POSTGRESQL"
    POWER_BI = "POWER_BI"
    SALESFORCE = "SALESFORCE"
    SAP = "SAP"
    SERVICENOW = "SERVICENOW"
    SNOWFLAKE = "SNOWFLAKE"
    STREAM_NATIVE = "STREAM_NATIVE"
    TABLEAU = "TABLEAU"
    TERADATA = "TERADATA"
    WORKDAY = "WORKDAY"


@dataclass
class TableConstraint:
    """A table constraint, as defined by *one* of the following fields being set:
    **primary_key_constraint**, **foreign_key_constraint**, **named_table_constraint**."""

    foreign_key_constraint: Optional[ForeignKeyConstraint] = None

    named_table_constraint: Optional[NamedTableConstraint] = None

    primary_key_constraint: Optional[PrimaryKeyConstraint] = None

    def as_dict(self) -> dict:
        """Serializes the TableConstraint into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.foreign_key_constraint:
            body["foreign_key_constraint"] = self.foreign_key_constraint.as_dict()
        if self.named_table_constraint:
            body["named_table_constraint"] = self.named_table_constraint.as_dict()
        if self.primary_key_constraint:
            body["primary_key_constraint"] = self.primary_key_constraint.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableConstraint into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.foreign_key_constraint:
            body["foreign_key_constraint"] = self.foreign_key_constraint
        if self.named_table_constraint:
            body["named_table_constraint"] = self.named_table_constraint
        if self.primary_key_constraint:
            body["primary_key_constraint"] = self.primary_key_constraint
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableConstraint:
        """Deserializes the TableConstraint from a dictionary."""
        return cls(
            foreign_key_constraint=_from_dict(d, "foreign_key_constraint", ForeignKeyConstraint),
            named_table_constraint=_from_dict(d, "named_table_constraint", NamedTableConstraint),
            primary_key_constraint=_from_dict(d, "primary_key_constraint", PrimaryKeyConstraint),
        )


@dataclass
class TableDependency:
    """A table that is dependent on a SQL object."""

    table_full_name: str
    """Full name of the dependent table, in the form of
    **catalog_name**.**schema_name**.**table_name**."""

    def as_dict(self) -> dict:
        """Serializes the TableDependency into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.table_full_name is not None:
            body["table_full_name"] = self.table_full_name
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableDependency into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.table_full_name is not None:
            body["table_full_name"] = self.table_full_name
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableDependency:
        """Deserializes the TableDependency from a dictionary."""
        return cls(table_full_name=d.get("table_full_name", None))


@dataclass
class TableExistsResponse:
    table_exists: Optional[bool] = None
    """Whether the table exists or not."""

    def as_dict(self) -> dict:
        """Serializes the TableExistsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.table_exists is not None:
            body["table_exists"] = self.table_exists
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableExistsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.table_exists is not None:
            body["table_exists"] = self.table_exists
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableExistsResponse:
        """Deserializes the TableExistsResponse from a dictionary."""
        return cls(table_exists=d.get("table_exists", None))


@dataclass
class TableInfo:
    """A table resides in the third layer of Unity Catalog's three-level namespace and holds rows of
    data organized in columns. Besides managed and external tables, it covers views, materialized
    views, streaming tables, metric views, foreign tables and shallow clones, which table_type
    distinguishes."""

    access_point: Optional[str] = None
    """The AWS access point to use when accessing S3 for the storage location of this table."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_name: Optional[str] = None
    """Name of parent catalog. Required for creation using catalog and schema names."""

    columns: Optional[List[ColumnInfo]] = None
    """The array of **ColumnInfo** definitions of the table's columns."""

    comment: Optional[str] = None
    """User-provided free-form text description."""

    created_at: Optional[int] = None
    """Time at which this table was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """Username of table creator."""

    data_access_configuration_id: Optional[str] = None
    """Unique ID of the Data Access Configuration to use with the table data."""

    data_source_format: Optional[DataSourceFormat] = None
    """The format of the data that backs the table, such as DELTA, PARQUET, CSV or JSON. Foreign tables
    report the external system that holds them, for example SNOWFLAKE_FORMAT or MYSQL_FORMAT."""

    deleted_at: Optional[int] = None
    """Time at which this table was deleted, in epoch milliseconds. Field is omitted if table is not
    deleted."""

    delta_runtime_properties_kvpairs: Optional[DeltaRuntimePropertiesKvPairs] = None
    """Information pertaining to current state of the delta table."""

    effective_predictive_optimization_flag: Optional[EffectivePredictiveOptimizationFlag] = None
    """The predictive optimization setting that is in effect for the table once inherited values are
    resolved."""

    enable_predictive_optimization: Optional[EnablePredictiveOptimization] = None
    """Whether predictive optimization is enabled for this table. Valid values are ENABLE, DISABLE and
    INHERIT, where INHERIT applies the setting of the parent schema. It is ignored when creating a
    table. See https://docs.databricks.com/aws/en/optimizations/predictive-optimization for details."""

    encryption_details: Optional[EncryptionDetails] = None

    full_name: Optional[str] = None
    """Full name of table, in form of **catalog_name**.**schema_name**.**table_name**"""

    metastore_id: Optional[str] = None
    """Unique identifier of parent metastore."""

    name: Optional[str] = None
    """Name of table, relative to parent schema."""

    owner: Optional[str] = None
    """The user or group that owns the table. The principal that creates the table becomes its owner."""

    pipeline_id: Optional[str] = None
    """The pipeline ID of the table. Applicable for tables created by pipelines (Materialized View,
    Streaming Table, etc.)."""

    properties: Optional[Dict[str, str]] = None
    """A map of key-value properties attached to the securable."""

    row_filter: Optional[TableRowFilter] = None
    """The row filter function applied to the table, if any. A row filter is a SQL user-defined
    function that decides which rows a query returns. See
    https://docs.databricks.com/aws/en/tables/row-and-column-filters for details."""

    schema_name: Optional[str] = None
    """Name of parent schema relative to its parent catalog. Required for creation using catalog and
    schema names."""

    securable_kind_manifest: Optional[SecurableKindManifest] = None
    """SecurableKindManifest of table, including capabilities the table has."""

    sql_path: Optional[str] = None
    """List of schemes whose objects can be referenced without qualification."""

    storage_credential_name: Optional[str] = None
    """Name of the storage credential, when a storage credential is configured for use with this table."""

    storage_location: Optional[str] = None
    """The cloud storage URL under which the data files of the table are stored. For an EXTERNAL table,
    it must be set on creation to a path within an existing external location. For a MANAGED table,
    the server assigns a path under the managed storage location of the parent schema, catalog or
    metastore and returns it in this field. Views have no storage location."""

    table_constraints: Optional[List[TableConstraint]] = None
    """List of table constraints. Note: this field is not set in the output of the **listTables** API."""

    table_id: Optional[str] = None
    """The unique identifier of the table."""

    table_type: Optional[TableType] = None
    """The type of the table. MANAGED tables store their data in storage that Unity Catalog manages,
    EXTERNAL tables store it in a registered external location, FOREIGN tables mirror objects of an
    external database through a connection, and the shallow clone types reference the data files of
    a base table. VIEW, MATERIALIZED_VIEW, STREAMING_TABLE and METRIC_VIEW are defined by a view
    definition. See https://docs.databricks.com/aws/en/tables/ for an overview of the table types."""

    updated_at: Optional[int] = None
    """Time at which this table was last modified, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """Username of user who last modified the table."""

    view_definition: Optional[str] = None
    """View definition SQL (when **table_type** is **VIEW**, **MATERIALIZED_VIEW**, or
    **STREAMING_TABLE**)"""

    view_dependencies: Optional[DependencyList] = None
    """View dependencies (when table_type == **VIEW** or **MATERIALIZED_VIEW**, **STREAMING_TABLE**)
    
    - when DependencyList is None, the dependency is not provided;
    - when DependencyList is an empty list, the dependency is provided but is empty;
    - when DependencyList is not an empty list, dependencies are provided and recorded. Note: this
      field is not set in the output of the **listTables** API."""

    def as_dict(self) -> dict:
        """Serializes the TableInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.data_access_configuration_id is not None:
            body["data_access_configuration_id"] = self.data_access_configuration_id
        if self.data_source_format is not None:
            body["data_source_format"] = self.data_source_format.value
        if self.deleted_at is not None:
            body["deleted_at"] = self.deleted_at
        if self.delta_runtime_properties_kvpairs:
            body["delta_runtime_properties_kvpairs"] = self.delta_runtime_properties_kvpairs.as_dict()
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag.as_dict()
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization.value
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details.as_dict()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.properties:
            body["properties"] = self.properties
        if self.row_filter:
            body["row_filter"] = self.row_filter.as_dict()
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.securable_kind_manifest:
            body["securable_kind_manifest"] = self.securable_kind_manifest.as_dict()
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        if self.storage_credential_name is not None:
            body["storage_credential_name"] = self.storage_credential_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.table_constraints:
            body["table_constraints"] = [v.as_dict() for v in self.table_constraints]
        if self.table_id is not None:
            body["table_id"] = self.table_id
        if self.table_type is not None:
            body["table_type"] = self.table_type.value
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.view_definition is not None:
            body["view_definition"] = self.view_definition
        if self.view_dependencies:
            body["view_dependencies"] = self.view_dependencies.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.columns:
            body["columns"] = self.columns
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.data_access_configuration_id is not None:
            body["data_access_configuration_id"] = self.data_access_configuration_id
        if self.data_source_format is not None:
            body["data_source_format"] = self.data_source_format
        if self.deleted_at is not None:
            body["deleted_at"] = self.deleted_at
        if self.delta_runtime_properties_kvpairs:
            body["delta_runtime_properties_kvpairs"] = self.delta_runtime_properties_kvpairs
        if self.effective_predictive_optimization_flag:
            body["effective_predictive_optimization_flag"] = self.effective_predictive_optimization_flag
        if self.enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = self.enable_predictive_optimization
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.pipeline_id is not None:
            body["pipeline_id"] = self.pipeline_id
        if self.properties:
            body["properties"] = self.properties
        if self.row_filter:
            body["row_filter"] = self.row_filter
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.securable_kind_manifest:
            body["securable_kind_manifest"] = self.securable_kind_manifest
        if self.sql_path is not None:
            body["sql_path"] = self.sql_path
        if self.storage_credential_name is not None:
            body["storage_credential_name"] = self.storage_credential_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.table_constraints:
            body["table_constraints"] = self.table_constraints
        if self.table_id is not None:
            body["table_id"] = self.table_id
        if self.table_type is not None:
            body["table_type"] = self.table_type
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.view_definition is not None:
            body["view_definition"] = self.view_definition
        if self.view_dependencies:
            body["view_dependencies"] = self.view_dependencies
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableInfo:
        """Deserializes the TableInfo from a dictionary."""
        return cls(
            access_point=d.get("access_point", None),
            browse_only=d.get("browse_only", None),
            catalog_name=d.get("catalog_name", None),
            columns=_repeated_dict(d, "columns", ColumnInfo),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            data_access_configuration_id=d.get("data_access_configuration_id", None),
            data_source_format=_enum(d, "data_source_format", DataSourceFormat),
            deleted_at=_int64(d, "deleted_at"),
            delta_runtime_properties_kvpairs=_from_dict(
                d, "delta_runtime_properties_kvpairs", DeltaRuntimePropertiesKvPairs
            ),
            effective_predictive_optimization_flag=_from_dict(
                d, "effective_predictive_optimization_flag", EffectivePredictiveOptimizationFlag
            ),
            enable_predictive_optimization=_enum(d, "enable_predictive_optimization", EnablePredictiveOptimization),
            encryption_details=_from_dict(d, "encryption_details", EncryptionDetails),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            pipeline_id=d.get("pipeline_id", None),
            properties=d.get("properties", None),
            row_filter=_from_dict(d, "row_filter", TableRowFilter),
            schema_name=d.get("schema_name", None),
            securable_kind_manifest=_from_dict(d, "securable_kind_manifest", SecurableKindManifest),
            sql_path=d.get("sql_path", None),
            storage_credential_name=d.get("storage_credential_name", None),
            storage_location=d.get("storage_location", None),
            table_constraints=_repeated_dict(d, "table_constraints", TableConstraint),
            table_id=d.get("table_id", None),
            table_type=_enum(d, "table_type", TableType),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            view_definition=d.get("view_definition", None),
            view_dependencies=_from_dict(d, "view_dependencies", DependencyList),
        )


class TableOperation(Enum):
    READ = "READ"
    READ_WRITE = "READ_WRITE"


@dataclass
class TableRowFilter:
    function_name: str
    """The full name of the row filter SQL UDF."""

    input_column_names: List[str]
    """The list of table columns to be passed as input to the row filter function. The column types
    should match the types of the filter function arguments."""

    input_arguments: Optional[List[PolicyFunctionArgument]] = None
    """The list of table columns or literals to be passed as additional arguments to a row filter
    function, carrying the type (column reference vs constant literal) of each argument. Deprecated:
    use input_column_names instead."""

    def as_dict(self) -> dict:
        """Serializes the TableRowFilter into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.input_arguments:
            body["input_arguments"] = [v.as_dict() for v in self.input_arguments]
        if self.input_column_names:
            body["input_column_names"] = [v for v in self.input_column_names]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableRowFilter into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.function_name is not None:
            body["function_name"] = self.function_name
        if self.input_arguments:
            body["input_arguments"] = self.input_arguments
        if self.input_column_names:
            body["input_column_names"] = self.input_column_names
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableRowFilter:
        """Deserializes the TableRowFilter from a dictionary."""
        return cls(
            function_name=d.get("function_name", None),
            input_arguments=_repeated_dict(d, "input_arguments", PolicyFunctionArgument),
            input_column_names=d.get("input_column_names", None),
        )


@dataclass
class TableSummary:
    full_name: Optional[str] = None
    """The full name of the table."""

    securable_kind_manifest: Optional[SecurableKindManifest] = None
    """SecurableKindManifest of table, including capabilities the table has."""

    table_type: Optional[TableType] = None
    """The type of the table, with the same meaning as table_type on TableInfo."""

    def as_dict(self) -> dict:
        """Serializes the TableSummary into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.securable_kind_manifest:
            body["securable_kind_manifest"] = self.securable_kind_manifest.as_dict()
        if self.table_type is not None:
            body["table_type"] = self.table_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TableSummary into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.securable_kind_manifest:
            body["securable_kind_manifest"] = self.securable_kind_manifest
        if self.table_type is not None:
            body["table_type"] = self.table_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TableSummary:
        """Deserializes the TableSummary from a dictionary."""
        return cls(
            full_name=d.get("full_name", None),
            securable_kind_manifest=_from_dict(d, "securable_kind_manifest", SecurableKindManifest),
            table_type=_enum(d, "table_type", TableType),
        )


class TableType(Enum):
    EXTERNAL = "EXTERNAL"
    EXTERNAL_SHALLOW_CLONE = "EXTERNAL_SHALLOW_CLONE"
    FOREIGN = "FOREIGN"
    MANAGED = "MANAGED"
    MANAGED_SHALLOW_CLONE = "MANAGED_SHALLOW_CLONE"
    MATERIALIZED_VIEW = "MATERIALIZED_VIEW"
    METRIC_VIEW = "METRIC_VIEW"
    STREAMING_TABLE = "STREAMING_TABLE"
    VIEW = "VIEW"


class TagAssignmentSourceType(Enum):
    """Enum representing the source type of a tag assignment"""

    TAG_ASSIGNMENT_SOURCE_TYPE_SYSTEM_DATA_CLASSIFICATION = "TAG_ASSIGNMENT_SOURCE_TYPE_SYSTEM_DATA_CLASSIFICATION"


@dataclass
class TagIntrospectionExpression:
    """An expression that introspects tags at query time."""

    column_tag_value: Optional[ColumnTagValueExtraction] = None
    """Extracts the value of a column-level tag."""

    tag_value: Optional[TagValueExtraction] = None
    """Extracts the value of a securable-level tag."""

    def as_dict(self) -> dict:
        """Serializes the TagIntrospectionExpression into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.column_tag_value:
            body["column_tag_value"] = self.column_tag_value.as_dict()
        if self.tag_value:
            body["tag_value"] = self.tag_value.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TagIntrospectionExpression into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.column_tag_value:
            body["column_tag_value"] = self.column_tag_value
        if self.tag_value:
            body["tag_value"] = self.tag_value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TagIntrospectionExpression:
        """Deserializes the TagIntrospectionExpression from a dictionary."""
        return cls(
            column_tag_value=_from_dict(d, "column_tag_value", ColumnTagValueExtraction),
            tag_value=_from_dict(d, "tag_value", TagValueExtraction),
        )


@dataclass
class TagKeyValue:
    key: Optional[str] = None
    """name of the tag"""

    value: Optional[str] = None
    """value of the tag associated with the key, could be optional"""

    def as_dict(self) -> dict:
        """Serializes the TagKeyValue into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TagKeyValue into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.key is not None:
            body["key"] = self.key
        if self.value is not None:
            body["value"] = self.value
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TagKeyValue:
        """Deserializes the TagKeyValue from a dictionary."""
        return cls(key=d.get("key", None), value=d.get("value", None))


@dataclass
class TagValueExtraction:
    """Extracts the value of a securable-level tag: get_tag_value("tagKey")."""

    tag_key: str
    """1024 matches the max_length on FunctionArgument.constant above."""

    def as_dict(self) -> dict:
        """Serializes the TagValueExtraction into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TagValueExtraction into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.tag_key is not None:
            body["tag_key"] = self.tag_key
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TagValueExtraction:
        """Deserializes the TagValueExtraction from a dictionary."""
        return cls(tag_key=d.get("tag_key", None))


@dataclass
class TemporaryCredentials:
    aws_temp_credentials: Optional[AwsCredentials] = None
    """Temporary AWS credentials that can be used to sign AWS API requests."""

    azure_aad: Optional[AzureActiveDirectoryToken] = None
    """A Microsoft Entra ID (formerly Azure Active Directory) token that is issued for the credential's
    identity."""

    expiration_time: Optional[int] = None
    """Server time when the credential will expire, in epoch milliseconds. The API client is advised to
    cache the credential given this expiration time."""

    gcp_oauth_token: Optional[GcpOauthToken] = None
    """A GCP OAuth 2.0 access token that is issued for the credential's service account."""

    r2_temp_credentials: Optional[R2Credentials] = None
    """Temporary Cloudflare R2 credentials that can be used with the R2 S3-compatible API."""

    def as_dict(self) -> dict:
        """Serializes the TemporaryCredentials into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials.as_dict()
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad.as_dict()
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token.as_dict()
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TemporaryCredentials into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_temp_credentials:
            body["aws_temp_credentials"] = self.aws_temp_credentials
        if self.azure_aad:
            body["azure_aad"] = self.azure_aad
        if self.expiration_time is not None:
            body["expiration_time"] = self.expiration_time
        if self.gcp_oauth_token:
            body["gcp_oauth_token"] = self.gcp_oauth_token
        if self.r2_temp_credentials:
            body["r2_temp_credentials"] = self.r2_temp_credentials
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TemporaryCredentials:
        """Deserializes the TemporaryCredentials from a dictionary."""
        return cls(
            aws_temp_credentials=_from_dict(d, "aws_temp_credentials", AwsCredentials),
            azure_aad=_from_dict(d, "azure_aad", AzureActiveDirectoryToken),
            expiration_time=_int64(d, "expiration_time"),
            gcp_oauth_token=_from_dict(d, "gcp_oauth_token", GcpOauthToken),
            r2_temp_credentials=_from_dict(d, "r2_temp_credentials", R2Credentials),
        )


@dataclass
class TriggeredUpdateStatus:
    """Detailed status of an online table. Shown if the online table is in the ONLINE_TRIGGERED_UPDATE
    or the ONLINE_NO_PENDING_UPDATE state."""

    last_processed_commit_version: Optional[int] = None
    """The last source table Delta version that was synced to the online table. Note that this Delta
    version may not be completely synced to the online table yet."""

    timestamp: Optional[str] = None
    """The timestamp of the last time any data was synchronized from the source table to the online
    table."""

    triggered_update_progress: Optional[PipelineProgress] = None
    """Progress of the active data synchronization pipeline."""

    def as_dict(self) -> dict:
        """Serializes the TriggeredUpdateStatus into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.triggered_update_progress:
            body["triggered_update_progress"] = self.triggered_update_progress.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the TriggeredUpdateStatus into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.last_processed_commit_version is not None:
            body["last_processed_commit_version"] = self.last_processed_commit_version
        if self.timestamp is not None:
            body["timestamp"] = self.timestamp
        if self.triggered_update_progress:
            body["triggered_update_progress"] = self.triggered_update_progress
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> TriggeredUpdateStatus:
        """Deserializes the TriggeredUpdateStatus from a dictionary."""
        return cls(
            last_processed_commit_version=_int64(d, "last_processed_commit_version"),
            timestamp=d.get("timestamp", None),
            triggered_update_progress=_from_dict(d, "triggered_update_progress", PipelineProgress),
        )


@dataclass
class UnassignResponse:
    def as_dict(self) -> dict:
        """Serializes the UnassignResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UnassignResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UnassignResponse:
        """Deserializes the UnassignResponse from a dictionary."""
        return cls()


@dataclass
class UpdateAccountsMetastore:
    delta_sharing_organization_name: Optional[str] = None
    """The organization name of a Delta Sharing entity, to be used in Databricks-to-Databricks Delta
    Sharing as the official name."""

    delta_sharing_recipient_token_lifetime_in_seconds: Optional[int] = None
    """The lifetime of delta sharing recipient token in seconds."""

    delta_sharing_scope: Optional[DeltaSharingScopeEnum] = None
    """The scope of Delta Sharing enabled for the metastore."""

    external_access_enabled: Optional[bool] = None
    """Whether to allow non-DBR clients to directly access entities under the metastore."""

    owner: Optional[str] = None
    """The owner of the metastore."""

    privilege_model_version: Optional[str] = None
    """Privilege model version of the metastore, of the form ``major.minor`` (e.g., ``1.0``)."""

    storage_root_credential_id: Optional[str] = None
    """UUID of storage credential to access the metastore storage_root."""

    def as_dict(self) -> dict:
        """Serializes the UpdateAccountsMetastore into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope.value
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateAccountsMetastore into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = self.delta_sharing_organization_name
        if self.delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                self.delta_sharing_recipient_token_lifetime_in_seconds
            )
        if self.delta_sharing_scope is not None:
            body["delta_sharing_scope"] = self.delta_sharing_scope
        if self.external_access_enabled is not None:
            body["external_access_enabled"] = self.external_access_enabled
        if self.owner is not None:
            body["owner"] = self.owner
        if self.privilege_model_version is not None:
            body["privilege_model_version"] = self.privilege_model_version
        if self.storage_root_credential_id is not None:
            body["storage_root_credential_id"] = self.storage_root_credential_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateAccountsMetastore:
        """Deserializes the UpdateAccountsMetastore from a dictionary."""
        return cls(
            delta_sharing_organization_name=d.get("delta_sharing_organization_name", None),
            delta_sharing_recipient_token_lifetime_in_seconds=_int64(
                d, "delta_sharing_recipient_token_lifetime_in_seconds"
            ),
            delta_sharing_scope=_enum(d, "delta_sharing_scope", DeltaSharingScopeEnum),
            external_access_enabled=d.get("external_access_enabled", None),
            owner=d.get("owner", None),
            privilege_model_version=d.get("privilege_model_version", None),
            storage_root_credential_id=d.get("storage_root_credential_id", None),
        )


@dataclass
class UpdateAccountsStorageCredential:
    """A storage credential represents an authentication and authorization mechanism for accessing data
    stored on your cloud tenant. It holds exactly one cloud credential, for example an AWS IAM role,
    an Azure managed identity or service principal, or a GCP service account. Only the field for the
    selected credential type is set in requests and responses."""

    aws_iam_role: Optional[AwsIamRoleRequest] = None
    """The AWS IAM role configuration."""

    azure_managed_identity: Optional[AzureManagedIdentityResponse] = None
    """The Azure managed identity configuration."""

    azure_service_principal: Optional[AzureServicePrincipal] = None
    """The Azure service principal configuration."""

    cloudflare_api_token: Optional[CloudflareApiToken] = None
    """The Cloudflare API token configuration."""

    comment: Optional[str] = None
    """Comment associated with the credential."""

    databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountRequest] = None
    """The Databricks managed GCP service account configuration."""

    isolation_mode: Optional[IsolationMode] = None
    """Whether the current securable is accessible from all workspaces or a specific set of workspaces."""

    owner: Optional[str] = None
    """Username of current owner of credential."""

    read_only: Optional[bool] = None
    """Whether the credential is usable only for read operations. Only applicable when purpose is
    **STORAGE**."""

    def as_dict(self) -> dict:
        """Serializes the UpdateAccountsStorageCredential into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role.as_dict()
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity.as_dict()
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal.as_dict()
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token.as_dict()
        if self.comment is not None:
            body["comment"] = self.comment
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account.as_dict()
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode.value
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateAccountsStorageCredential into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.aws_iam_role:
            body["aws_iam_role"] = self.aws_iam_role
        if self.azure_managed_identity:
            body["azure_managed_identity"] = self.azure_managed_identity
        if self.azure_service_principal:
            body["azure_service_principal"] = self.azure_service_principal
        if self.cloudflare_api_token:
            body["cloudflare_api_token"] = self.cloudflare_api_token
        if self.comment is not None:
            body["comment"] = self.comment
        if self.databricks_gcp_service_account:
            body["databricks_gcp_service_account"] = self.databricks_gcp_service_account
        if self.isolation_mode is not None:
            body["isolation_mode"] = self.isolation_mode
        if self.owner is not None:
            body["owner"] = self.owner
        if self.read_only is not None:
            body["read_only"] = self.read_only
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateAccountsStorageCredential:
        """Deserializes the UpdateAccountsStorageCredential from a dictionary."""
        return cls(
            aws_iam_role=_from_dict(d, "aws_iam_role", AwsIamRoleRequest),
            azure_managed_identity=_from_dict(d, "azure_managed_identity", AzureManagedIdentityResponse),
            azure_service_principal=_from_dict(d, "azure_service_principal", AzureServicePrincipal),
            cloudflare_api_token=_from_dict(d, "cloudflare_api_token", CloudflareApiToken),
            comment=d.get("comment", None),
            databricks_gcp_service_account=_from_dict(
                d, "databricks_gcp_service_account", DatabricksGcpServiceAccountRequest
            ),
            isolation_mode=_enum(d, "isolation_mode", IsolationMode),
            owner=d.get("owner", None),
            read_only=d.get("read_only", None),
        )


@dataclass
class UpdateAssignmentResponse:
    def as_dict(self) -> dict:
        """Serializes the UpdateAssignmentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateAssignmentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateAssignmentResponse:
        """Deserializes the UpdateAssignmentResponse from a dictionary."""
        return cls()


@dataclass
class UpdateCatalogWorkspaceBindingsResponse:
    workspaces: Optional[List[int]] = None
    """The IDs of the workspaces that are bound to the catalog."""

    def as_dict(self) -> dict:
        """Serializes the UpdateCatalogWorkspaceBindingsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.workspaces:
            body["workspaces"] = [v for v in self.workspaces]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateCatalogWorkspaceBindingsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.workspaces:
            body["workspaces"] = self.workspaces
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateCatalogWorkspaceBindingsResponse:
        """Deserializes the UpdateCatalogWorkspaceBindingsResponse from a dictionary."""
        return cls(workspaces=_repeated_int64(d, "workspaces"))


@dataclass
class UpdateMetastoreAssignment:
    workspace_id: int
    """A workspace ID."""

    default_catalog_name: Optional[str] = None
    """The name of the default catalog in the metastore. This field is deprecated. Please use "Default
    Namespace API" to configure the default catalog for a Databricks workspace."""

    metastore_id: Optional[str] = None
    """The unique ID of the metastore."""

    def as_dict(self) -> dict:
        """Serializes the UpdateMetastoreAssignment into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateMetastoreAssignment into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.default_catalog_name is not None:
            body["default_catalog_name"] = self.default_catalog_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateMetastoreAssignment:
        """Deserializes the UpdateMetastoreAssignment from a dictionary."""
        return cls(
            default_catalog_name=d.get("default_catalog_name", None),
            metastore_id=d.get("metastore_id", None),
            workspace_id=_int64(d, "workspace_id"),
        )


@dataclass
class UpdatePermissionsResponse:
    privilege_assignments: Optional[List[PrivilegeAssignment]] = None
    """The privileges assigned to each principal"""

    def as_dict(self) -> dict:
        """Serializes the UpdatePermissionsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.privilege_assignments:
            body["privilege_assignments"] = [v.as_dict() for v in self.privilege_assignments]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdatePermissionsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.privilege_assignments:
            body["privilege_assignments"] = self.privilege_assignments
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdatePermissionsResponse:
        """Deserializes the UpdatePermissionsResponse from a dictionary."""
        return cls(privilege_assignments=_repeated_dict(d, "privilege_assignments", PrivilegeAssignment))


@dataclass
class UpdateRequestExternalLineage:
    """A lineage relationship between a source object and a target object, where at least one of the
    two is an external metadata object. The other object can be a Unity Catalog table, a cloud
    storage path, a model version, or another external metadata object. A relationship is identified
    by its source and target; optional column mappings and key-value properties describe the data
    flow between them."""

    source: ExternalLineageObject
    """Source object of the external lineage relationship."""

    target: ExternalLineageObject
    """Target object of the external lineage relationship."""

    columns: Optional[List[ColumnRelationship]] = None
    """List of column relationships between source and target objects. The combined size of all source
    and target column names is limited."""

    id: Optional[str] = None
    """Unique identifier of the external lineage relationship."""

    properties: Optional[Dict[str, str]] = None
    """Key-value properties associated with the external lineage relationship. The combined length of
    all keys and values must not exceed 5000 characters."""

    def as_dict(self) -> dict:
        """Serializes the UpdateRequestExternalLineage into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.columns:
            body["columns"] = [v.as_dict() for v in self.columns]
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source.as_dict()
        if self.target:
            body["target"] = self.target.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateRequestExternalLineage into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.columns:
            body["columns"] = self.columns
        if self.id is not None:
            body["id"] = self.id
        if self.properties:
            body["properties"] = self.properties
        if self.source:
            body["source"] = self.source
        if self.target:
            body["target"] = self.target
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateRequestExternalLineage:
        """Deserializes the UpdateRequestExternalLineage from a dictionary."""
        return cls(
            columns=_repeated_dict(d, "columns", ColumnRelationship),
            id=d.get("id", None),
            properties=d.get("properties", None),
            source=_from_dict(d, "source", ExternalLineageObject),
            target=_from_dict(d, "target", ExternalLineageObject),
        )


@dataclass
class UpdateResponse:
    def as_dict(self) -> dict:
        """Serializes the UpdateResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateResponse:
        """Deserializes the UpdateResponse from a dictionary."""
        return cls()


@dataclass
class UpdateWorkspaceBindingsResponse:
    """A list of workspace IDs that are bound to the securable"""

    bindings: Optional[List[WorkspaceBinding]] = None
    """List of workspace bindings."""

    def as_dict(self) -> dict:
        """Serializes the UpdateWorkspaceBindingsResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bindings:
            body["bindings"] = [v.as_dict() for v in self.bindings]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UpdateWorkspaceBindingsResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bindings:
            body["bindings"] = self.bindings
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UpdateWorkspaceBindingsResponse:
        """Deserializes the UpdateWorkspaceBindingsResponse from a dictionary."""
        return cls(bindings=_repeated_dict(d, "bindings", WorkspaceBinding))


@dataclass
class UrlConfiguration:
    """Access request URLs shared by every workspace in a metastore."""

    dynamic_url: Optional[str] = None
    """The URL template for access requests on catalogs and the securables inside them, such as
    schemas, tables, volumes, functions, and registered models. Placeholders are replaced with
    percent-encoded values from the requested securable: ``{catalog}`` with the catalog name
    (``main``), ``{catalog.schema}`` with the catalog and schema names (``main.sales``),
    ``{catalog.schema.object}`` with the full name (``main.sales.orders``), ``{securable_type}``
    with the securable type (``TABLE``), and ``{securable_id}`` with the securable ID. Name
    placeholders leave out levels the securable does not have, so ``{catalog.schema.object}`` is
    ``main.sales`` for a schema. When the deepest name placeholder stops above the requested
    securable, such as ``{catalog.schema}`` for a table, ``{securable_type}`` and ``{securable_id}``
    describe that parent. If the filled-in URL is longer than 4,096 characters, the **redirect_url**
    is used instead.
    
    Must start with ``http://`` or ``https://``, contain only printable ASCII characters without
    spaces or backslashes, and be at most 2,048 characters. Braces are only allowed around a
    placeholder."""

    redirect_url: Optional[str] = None
    """The URL for access requests on the metastore and on securables outside catalogs, such as
    external locations, connections, and credentials. Also used for catalogs and the securables
    inside them when **dynamic_url** is not set or cannot produce a valid URL. Must start with
    ``http://`` or ``https://``, contain only printable ASCII characters without spaces or
    backslashes, and be at most 2,048 characters."""

    syntax_version: Optional[int] = None
    """The version of the placeholder syntax used in **dynamic_url**. The only supported version is
    ``1``."""

    def as_dict(self) -> dict:
        """Serializes the UrlConfiguration into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.dynamic_url is not None:
            body["dynamic_url"] = self.dynamic_url
        if self.redirect_url is not None:
            body["redirect_url"] = self.redirect_url
        if self.syntax_version is not None:
            body["syntax_version"] = self.syntax_version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the UrlConfiguration into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.dynamic_url is not None:
            body["dynamic_url"] = self.dynamic_url
        if self.redirect_url is not None:
            body["redirect_url"] = self.redirect_url
        if self.syntax_version is not None:
            body["syntax_version"] = self.syntax_version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> UrlConfiguration:
        """Deserializes the UrlConfiguration from a dictionary."""
        return cls(
            dynamic_url=d.get("dynamic_url", None),
            redirect_url=d.get("redirect_url", None),
            syntax_version=d.get("syntax_version", None),
        )


@dataclass
class ValidateCredentialResponse:
    is_dir: Optional[bool] = None
    """Whether the tested location is a directory in cloud storage. Only applicable for when purpose is
    **STORAGE**."""

    results: Optional[List[CredentialValidationResult]] = None
    """The results of the validation check."""

    def as_dict(self) -> dict:
        """Serializes the ValidateCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_dir is not None:
            body["isDir"] = self.is_dir
        if self.results:
            body["results"] = [v.as_dict() for v in self.results]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ValidateCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_dir is not None:
            body["isDir"] = self.is_dir
        if self.results:
            body["results"] = self.results
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ValidateCredentialResponse:
        """Deserializes the ValidateCredentialResponse from a dictionary."""
        return cls(is_dir=d.get("isDir", None), results=_repeated_dict(d, "results", CredentialValidationResult))


class ValidateCredentialResult(Enum):
    """A enum represents the result of the file operation"""

    FAIL = "FAIL"
    PASS = "PASS"
    SKIP = "SKIP"


@dataclass
class ValidateStorageCredentialResponse:
    is_dir: Optional[bool] = None
    """Whether the tested location is a directory in cloud storage."""

    results: Optional[List[ValidationResult]] = None
    """The results of the validation check."""

    def as_dict(self) -> dict:
        """Serializes the ValidateStorageCredentialResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.is_dir is not None:
            body["isDir"] = self.is_dir
        if self.results:
            body["results"] = [v.as_dict() for v in self.results]
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ValidateStorageCredentialResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.is_dir is not None:
            body["isDir"] = self.is_dir
        if self.results:
            body["results"] = self.results
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ValidateStorageCredentialResponse:
        """Deserializes the ValidateStorageCredentialResponse from a dictionary."""
        return cls(is_dir=d.get("isDir", None), results=_repeated_dict(d, "results", ValidationResult))


@dataclass
class ValidationResult:
    message: Optional[str] = None
    """Error message would exist when the result does not equal to **PASS**."""

    operation: Optional[ValidationResultOperation] = None
    """The operation tested."""

    result: Optional[ValidationResultResult] = None
    """The results of the tested operation."""

    def as_dict(self) -> dict:
        """Serializes the ValidationResult into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.operation is not None:
            body["operation"] = self.operation.value
        if self.result is not None:
            body["result"] = self.result.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ValidationResult into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.message is not None:
            body["message"] = self.message
        if self.operation is not None:
            body["operation"] = self.operation
        if self.result is not None:
            body["result"] = self.result
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ValidationResult:
        """Deserializes the ValidationResult from a dictionary."""
        return cls(
            message=d.get("message", None),
            operation=_enum(d, "operation", ValidationResultOperation),
            result=_enum(d, "result", ValidationResultResult),
        )


class ValidationResultOperation(Enum):
    """A enum represents the file operation performed on the external location with the storage
    credential"""

    DELETE = "DELETE"
    LIST = "LIST"
    PATH_EXISTS = "PATH_EXISTS"
    READ = "READ"
    WRITE = "WRITE"


class ValidationResultResult(Enum):
    """A enum represents the result of the file operation"""

    FAIL = "FAIL"
    PASS = "PASS"
    SKIP = "SKIP"


@dataclass
class VolumeInfo:
    access_point: Optional[str] = None
    """The AWS access point to use when accessing S3 for the storage location of this volume."""

    browse_only: Optional[bool] = None
    """Indicates whether the principal is limited to retrieving metadata for the associated object
    through the BROWSE privilege when include_browse is enabled in the request."""

    catalog_name: Optional[str] = None
    """The name of the catalog where the schema and the volume are"""

    comment: Optional[str] = None
    """The comment attached to the volume"""

    created_at: Optional[int] = None
    """Time at which the volume was created, in epoch milliseconds."""

    created_by: Optional[str] = None
    """The identifier of the user who created the volume"""

    encryption_details: Optional[EncryptionDetails] = None

    full_name: Optional[str] = None
    """The three-level (fully qualified) name of the volume, in the form catalog_name.schema_name.name."""

    metastore_id: Optional[str] = None
    """The unique identifier of the metastore"""

    name: Optional[str] = None
    """The name of the volume"""

    owner: Optional[str] = None
    """The user or group that owns the volume. The user who creates a volume becomes its owner; the
    owner can be changed afterwards with an update."""

    schema_name: Optional[str] = None
    """The name of the schema where the volume is"""

    storage_location: Optional[str] = None
    """The cloud storage URL where the files of the volume are stored. For an external volume, it must
    be set on creation to a path within an existing external location. For a managed volume, it must
    be omitted on creation; the volume is placed under the managed storage location of the parent
    schema, catalog, or metastore, and the assigned path is returned in this field."""

    updated_at: Optional[int] = None
    """Time at which the volume was last updated, in epoch milliseconds."""

    updated_by: Optional[str] = None
    """The identifier of the user who updated the volume last time"""

    volume_id: Optional[str] = None
    """The unique identifier of the volume"""

    volume_type: Optional[VolumeType] = None
    """The type of the volume. An external volume is located in the specified external location. A
    managed volume is located in the default location which is specified by the parent schema, or
    the parent catalog, or the Metastore. `Learn more
    <https://docs.databricks.com/aws/en/volumes/managed-vs-external>`__"""

    def as_dict(self) -> dict:
        """Serializes the VolumeInfo into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details.as_dict()
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.volume_id is not None:
            body["volume_id"] = self.volume_id
        if self.volume_type is not None:
            body["volume_type"] = self.volume_type.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the VolumeInfo into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.access_point is not None:
            body["access_point"] = self.access_point
        if self.browse_only is not None:
            body["browse_only"] = self.browse_only
        if self.catalog_name is not None:
            body["catalog_name"] = self.catalog_name
        if self.comment is not None:
            body["comment"] = self.comment
        if self.created_at is not None:
            body["created_at"] = self.created_at
        if self.created_by is not None:
            body["created_by"] = self.created_by
        if self.encryption_details:
            body["encryption_details"] = self.encryption_details
        if self.full_name is not None:
            body["full_name"] = self.full_name
        if self.metastore_id is not None:
            body["metastore_id"] = self.metastore_id
        if self.name is not None:
            body["name"] = self.name
        if self.owner is not None:
            body["owner"] = self.owner
        if self.schema_name is not None:
            body["schema_name"] = self.schema_name
        if self.storage_location is not None:
            body["storage_location"] = self.storage_location
        if self.updated_at is not None:
            body["updated_at"] = self.updated_at
        if self.updated_by is not None:
            body["updated_by"] = self.updated_by
        if self.volume_id is not None:
            body["volume_id"] = self.volume_id
        if self.volume_type is not None:
            body["volume_type"] = self.volume_type
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> VolumeInfo:
        """Deserializes the VolumeInfo from a dictionary."""
        return cls(
            access_point=d.get("access_point", None),
            browse_only=d.get("browse_only", None),
            catalog_name=d.get("catalog_name", None),
            comment=d.get("comment", None),
            created_at=_int64(d, "created_at"),
            created_by=d.get("created_by", None),
            encryption_details=_from_dict(d, "encryption_details", EncryptionDetails),
            full_name=d.get("full_name", None),
            metastore_id=d.get("metastore_id", None),
            name=d.get("name", None),
            owner=d.get("owner", None),
            schema_name=d.get("schema_name", None),
            storage_location=d.get("storage_location", None),
            updated_at=_int64(d, "updated_at"),
            updated_by=d.get("updated_by", None),
            volume_id=d.get("volume_id", None),
            volume_type=_enum(d, "volume_type", VolumeType),
        )


class VolumeOperation(Enum):
    READ_VOLUME = "READ_VOLUME"
    WRITE_VOLUME = "WRITE_VOLUME"


class VolumeType(Enum):
    EXTERNAL = "EXTERNAL"
    MANAGED = "MANAGED"


@dataclass
class WorkspaceBinding:
    """A binding between a workspace and a securable. When the isolation mode of the securable is
    ``ISOLATED``, only bound workspaces can access it."""

    workspace_id: int
    """The ID of the workspace that the binding applies to."""

    binding_type: Optional[WorkspaceBindingBindingType] = None
    """One of READ_WRITE/READ_ONLY. Default is READ_WRITE. Only catalogs support
    ``BINDING_TYPE_READ_ONLY``; other securable types accept only ``BINDING_TYPE_READ_WRITE``."""

    def as_dict(self) -> dict:
        """Serializes the WorkspaceBinding into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.binding_type is not None:
            body["binding_type"] = self.binding_type.value
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the WorkspaceBinding into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.binding_type is not None:
            body["binding_type"] = self.binding_type
        if self.workspace_id is not None:
            body["workspace_id"] = self.workspace_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> WorkspaceBinding:
        """Deserializes the WorkspaceBinding from a dictionary."""
        return cls(
            binding_type=_enum(d, "binding_type", WorkspaceBindingBindingType), workspace_id=_int64(d, "workspace_id")
        )


class WorkspaceBindingBindingType(Enum):
    """Using ``BINDING_TYPE_`` prefix here to avoid conflict with ``TableOperation`` enum in
    ``credentials_common.proto``."""

    BINDING_TYPE_READ_ONLY = "BINDING_TYPE_READ_ONLY"
    BINDING_TYPE_READ_WRITE = "BINDING_TYPE_READ_WRITE"


class AccountMetastoreAssignmentsAPI:
    """These APIs manage metastore assignments to a workspace."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self, workspace_id: int, metastore_id: str, *, metastore_assignment: Optional[CreateMetastoreAssignment] = None
    ) -> AccountsCreateMetastoreAssignmentResponse:
        """Creates an assignment to a metastore for a workspace

        :param workspace_id: int
          Workspace ID.
        :param metastore_id: str
          Unity Catalog metastore ID
        :param metastore_assignment: :class:`CreateMetastoreAssignment` (optional)

        :returns: :class:`AccountsCreateMetastoreAssignmentResponse`
        """

        body = {}
        if metastore_assignment is not None:
            body["metastore_assignment"] = metastore_assignment.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "POST",
            f"/api/2.0/accounts/{self._api.account_id}/workspaces/{workspace_id}/metastores/{metastore_id}",
            body=body,
            headers=headers,
        )
        return AccountsCreateMetastoreAssignmentResponse.from_dict(res)

    def delete(self, workspace_id: int, metastore_id: str) -> AccountsDeleteMetastoreAssignmentResponse:
        """Deletes a metastore assignment to a workspace, leaving the workspace with no metastore.

        :param workspace_id: int
          Workspace ID.
        :param metastore_id: str
          Unity Catalog metastore ID

        :returns: :class:`AccountsDeleteMetastoreAssignmentResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "DELETE",
            f"/api/2.0/accounts/{self._api.account_id}/workspaces/{workspace_id}/metastores/{metastore_id}",
            headers=headers,
        )
        return AccountsDeleteMetastoreAssignmentResponse.from_dict(res)

    def get(self, workspace_id: int) -> AccountsMetastoreAssignment:
        """Gets the metastore assignment, if any, for the workspace specified by ID. If the workspace is assigned
        a metastore, the mapping will be returned. If no metastore is assigned to the workspace, the
        assignment will not be found and a 404 returned.

        :param workspace_id: int
          Workspace ID.

        :returns: :class:`AccountsMetastoreAssignment`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "GET", f"/api/2.0/accounts/{self._api.account_id}/workspaces/{workspace_id}/metastore", headers=headers
        )
        return AccountsMetastoreAssignment.from_dict(res)

    def list(self, metastore_id: str) -> Iterator[int]:
        """Gets a list of all Databricks workspace IDs that have been assigned to given metastore.

        :param metastore_id: str
          Unity Catalog metastore ID

        :returns: Iterator over int
        """

        headers = {
            "Accept": "application/json",
        }

        json = self._api.do(
            "GET", f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/workspaces", headers=headers
        )
        parsed = ListAccountMetastoreAssignmentsResponse.from_dict(json).workspace_ids
        return parsed if parsed is not None else []

    def update(
        self, workspace_id: int, metastore_id: str, *, metastore_assignment: Optional[UpdateMetastoreAssignment] = None
    ) -> AccountsUpdateMetastoreAssignmentResponse:
        """Updates an assignment to a metastore for a workspace. Currently, only the default catalog may be
        updated.

        :param workspace_id: int
          Workspace ID.
        :param metastore_id: str
          Unity Catalog metastore ID
        :param metastore_assignment: :class:`UpdateMetastoreAssignment` (optional)

        :returns: :class:`AccountsUpdateMetastoreAssignmentResponse`
        """

        body = {}
        if metastore_assignment is not None:
            body["metastore_assignment"] = metastore_assignment.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "PUT",
            f"/api/2.0/accounts/{self._api.account_id}/workspaces/{workspace_id}/metastores/{metastore_id}",
            body=body,
            headers=headers,
        )
        return AccountsUpdateMetastoreAssignmentResponse.from_dict(res)


class AccountMetastoresAPI:
    """These APIs manage Unity Catalog metastores for an account. A metastore contains catalogs that can be
    associated with workspaces"""

    def __init__(self, api_client):
        self._api = api_client

    def create(self, *, metastore_info: Optional[CreateAccountsMetastore] = None) -> AccountsCreateMetastoreResponse:
        """Creates a Unity Catalog metastore.

        :param metastore_info: :class:`CreateAccountsMetastore` (optional)

        :returns: :class:`AccountsCreateMetastoreResponse`
        """

        body = {}
        if metastore_info is not None:
            body["metastore_info"] = metastore_info.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do("POST", f"/api/2.0/accounts/{self._api.account_id}/metastores", body=body, headers=headers)
        return AccountsCreateMetastoreResponse.from_dict(res)

    def delete(self, metastore_id: str, *, force: Optional[bool] = None) -> AccountsDeleteMetastoreResponse:
        """Deletes a Unity Catalog metastore for an account, both specified by ID.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param force: bool (optional)
          Force deletion even if the metastore is not empty. Default is false.

        :returns: :class:`AccountsDeleteMetastoreResponse`
        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "DELETE",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}",
            query=query,
            headers=headers,
        )
        return AccountsDeleteMetastoreResponse.from_dict(res)

    def get(self, metastore_id: str) -> AccountsGetMetastoreResponse:
        """Gets a Unity Catalog metastore from an account, both specified by ID.

        :param metastore_id: str
          Unity Catalog metastore ID

        :returns: :class:`AccountsGetMetastoreResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "GET", f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}", headers=headers
        )
        return AccountsGetMetastoreResponse.from_dict(res)

    def list(self) -> Iterator[MetastoreInfo]:
        """Gets all Unity Catalog metastores associated with an account specified by ID.


        :returns: Iterator over :class:`MetastoreInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        json = self._api.do("GET", f"/api/2.0/accounts/{self._api.account_id}/metastores", headers=headers)
        parsed = AccountsListMetastoresResponse.from_dict(json).metastores
        return parsed if parsed is not None else []

    def update(
        self, metastore_id: str, *, metastore_info: Optional[UpdateAccountsMetastore] = None
    ) -> AccountsUpdateMetastoreResponse:
        """Updates an existing Unity Catalog metastore.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param metastore_info: :class:`UpdateAccountsMetastore` (optional)
          Properties of the metastore to change.

        :returns: :class:`AccountsUpdateMetastoreResponse`
        """

        body = {}
        if metastore_info is not None:
            body["metastore_info"] = metastore_info.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "PUT", f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}", body=body, headers=headers
        )
        return AccountsUpdateMetastoreResponse.from_dict(res)


class AccountStorageCredentialsAPI:
    """These APIs manage storage credentials for a particular metastore."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        metastore_id: str,
        *,
        credential_info: Optional[CreateAccountsStorageCredential] = None,
        skip_validation: Optional[bool] = None,
    ) -> AccountsCreateStorageCredentialInfo:
        """Creates a new storage credential. The request object is specific to the cloud:

        - **AwsIamRole** for AWS credentials
        - **AzureServicePrincipal** for Azure credentials
        - **GcpServiceAccountKey** for GCP credentials

        The caller must be a metastore admin and have the ``CREATE_STORAGE_CREDENTIAL`` privilege on the
        metastore.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param credential_info: :class:`CreateAccountsStorageCredential` (optional)
        :param skip_validation: bool (optional)
          Optional, default false. Supplying true to this argument skips validation of the created set of
          credentials.

        :returns: :class:`AccountsCreateStorageCredentialInfo`
        """

        body = {}
        if credential_info is not None:
            body["credential_info"] = credential_info.as_dict()
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "POST",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/storage-credentials",
            body=body,
            headers=headers,
        )
        return AccountsCreateStorageCredentialInfo.from_dict(res)

    def delete(
        self, metastore_id: str, storage_credential_name: str, *, force: Optional[bool] = None
    ) -> AccountsDeleteStorageCredentialResponse:
        """Deletes a storage credential from the metastore. The caller must be an owner of the storage
        credential.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param storage_credential_name: str
          Name of the storage credential.
        :param force: bool (optional)
          Force deletion even if the Storage Credential is not empty. Default is false.

        :returns: :class:`AccountsDeleteStorageCredentialResponse`
        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "DELETE",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/storage-credentials/{storage_credential_name}",
            query=query,
            headers=headers,
        )
        return AccountsDeleteStorageCredentialResponse.from_dict(res)

    def get(self, metastore_id: str, storage_credential_name: str) -> AccountsStorageCredentialInfo:
        """Gets a storage credential from the metastore. The caller must be a metastore admin, the owner of the
        storage credential, or have a level of privilege on the storage credential.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param storage_credential_name: str
          Required. Name of the storage credential.

        :returns: :class:`AccountsStorageCredentialInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        res = self._api.do(
            "GET",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/storage-credentials/{storage_credential_name}",
            headers=headers,
        )
        return AccountsStorageCredentialInfo.from_dict(res)

    def list(self, metastore_id: str) -> Iterator[StorageCredentialInfo]:
        """Gets a list of all storage credentials that have been assigned to given metastore.

        :param metastore_id: str
          Unity Catalog metastore ID

        :returns: Iterator over :class:`StorageCredentialInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        json = self._api.do(
            "GET",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/storage-credentials",
            headers=headers,
        )
        parsed = ListAccountStorageCredentialsResponse.from_dict(json).storage_credentials
        return parsed if parsed is not None else []

    def update(
        self,
        metastore_id: str,
        storage_credential_name: str,
        *,
        credential_info: Optional[UpdateAccountsStorageCredential] = None,
        skip_validation: Optional[bool] = None,
    ) -> AccountsUpdateStorageCredentialResponse:
        """Updates a storage credential on the metastore. The caller must be the owner of the storage credential.
        If the caller is a metastore admin, only the **owner** credential can be changed.

        :param metastore_id: str
          Unity Catalog metastore ID
        :param storage_credential_name: str
          Name of the storage credential.
        :param credential_info: :class:`UpdateAccountsStorageCredential` (optional)
        :param skip_validation: bool (optional)
          Optional. Supplying true to this argument skips validation of the updated set of credentials.

        :returns: :class:`AccountsUpdateStorageCredentialResponse`
        """

        body = {}
        if credential_info is not None:
            body["credential_info"] = credential_info.as_dict()
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        res = self._api.do(
            "PUT",
            f"/api/2.0/accounts/{self._api.account_id}/metastores/{metastore_id}/storage-credentials/{storage_credential_name}",
            body=body,
            headers=headers,
        )
        return AccountsUpdateStorageCredentialResponse.from_dict(res)


class AiGatewayAPI:
    """Govern AI workloads in Unity Catalog. This API manages the Unity Catalog securables that bring centralized
    access control, lineage, and auditing to AI-serving entities: model services (governed access to
    foundation models and external LLMs), model provider services (governed resources for external model
    providers), and MCP services (governed Model Context Protocol servers)."""

    def __init__(self, api_client):
        self._api = api_client

    def create_mcp_service(self, mcp_service: McpService, parent: str, mcp_service_id: str) -> McpService:
        """Creates an MCP service in a Unity Catalog schema. An MCP (Model Context Protocol) service is a
        governed securable that registers an MCP server and exposes its tools for discovery, access control,
        and invocation. Specify its name in ``mcp_service_id``.

        You must be the owner of the parent schema or have the ``CREATE_SERVICE`` and ``USE_SCHEMA``
        privileges on the parent schema and ``USE_CATALOG`` on the parent catalog. You also need
        ``USE_CONNECTION`` on the connection the MCP service references.

        :param mcp_service: :class:`McpService`
          The MCP service to create. Do not set ``name``; the server derives it from ``parent`` and
          ``mcp_service_id``. ``source_connection`` is required.
        :param parent: str
          Name of the parent schema. Format: ``schemas/{catalog}.{schema}``. Each ``{...}`` component is
          capped at 255 characters individually.
        :param mcp_service_id: str
          Name of the MCP service within the parent schema. The name must not contain periods, spaces, forward
          slashes, percent signs, or control characters, and it is stored in lowercase.

        :returns: :class:`McpService`
        """

        body = mcp_service.as_dict()
        query = {}
        if mcp_service_id is not None:
            query["mcp_service_id"] = mcp_service_id
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/mcp-services", query=query, body=body, headers=headers)
        return McpService.from_dict(res)

    def create_mcp_service_user_mapped_credential(
        self, name: str, login: McpServiceUserMappedCredentialLogin
    ) -> McpServiceUserMappedCredential:
        """Logs the caller in to an MCP service: creates their per-user OAuth credential, or re-authenticates it
        if one already exists. The request body carries the OAuth exchange fields.

        You must be the owner of the MCP service or have ``EXECUTE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``.
        :param login: :class:`McpServiceUserMappedCredentialLogin`

        :returns: :class:`McpServiceUserMappedCredential`
        """

        body = login.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.1/unity-catalog/{name}/user-credentials", body=body, headers=headers)
        return McpServiceUserMappedCredential.from_dict(res)

    def create_model_provider_service(
        self, model_provider_service: ModelProviderService, parent: str, model_provider_service_id: str
    ) -> ModelProviderService:
        """Creates a model provider service in a Unity Catalog schema. A model provider service stores
        authentication and request configuration for an external model provider, such as OpenAI, Azure OpenAI,
        or Amazon Bedrock. Model services reference it to invoke the provider. Specify its name in
        ``model_provider_service_id``.

        You must be the owner of the parent schema or have the ``CREATE_SERVICE`` and ``USE_SCHEMA``
        privileges on the parent schema and ``USE_CATALOG`` on the parent catalog. Inline credentials
        additionally require ``CREATE_CONNECTION`` on the parent schema. When using a Unity Catalog service
        credential, you must have ``ACCESS`` on that credential.

        :param model_provider_service: :class:`ModelProviderService`
          The model provider service to create. Do not set ``name``; the server derives it from ``parent`` and
          ``model_provider_service_id``.
        :param parent: str
          Name of the parent schema. Format: ``schemas/{catalog}.{schema}``. Each ``{...}`` component is
          capped at 255 characters individually.
        :param model_provider_service_id: str
          Name of the model provider service within the parent schema. The name must not contain periods,
          spaces, forward slashes, percent signs, or control characters, must not end in ``_DO_NOT_MODIFY``,
          and must not exceed 241 characters. It is stored in lowercase.

        :returns: :class:`ModelProviderService`
        """

        body = model_provider_service.as_dict()
        query = {}
        if model_provider_service_id is not None:
            query["model_provider_service_id"] = model_provider_service_id
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", "/api/2.1/unity-catalog/model-provider-services", query=query, body=body, headers=headers
        )
        return ModelProviderService.from_dict(res)

    def create_model_service(self, model_service: ModelService, parent: str, model_service_id: str) -> ModelService:
        """Creates a model service in a Unity Catalog schema. A model service is a governed AI Gateway endpoint
        that routes inference requests to one or more model destinations. Specify its name in
        ``model_service_id``.

        You must be the owner of the parent schema or have the ``CREATE_SERVICE`` and ``USE_SCHEMA``
        privileges on the parent schema and ``USE_CATALOG`` on the parent catalog. For every destination, you
        also need ``USE_CATALOG`` and ``USE_SCHEMA`` on its parent and ``EXECUTE`` on the referenced Unity
        Catalog model or model provider service. A provisioned-throughput destination additionally requires
        ``CAN_MANAGE`` on its Model Serving endpoint. Configuring an inference table additionally requires
        ``CREATE_TABLE``.

        :param model_service: :class:`ModelService`
          The model service to create. Do not set ``name``; the server derives it from ``parent`` and
          ``model_service_id``.
        :param parent: str
          Name of the parent schema. Format: ``schemas/{catalog}.{schema}``. Each ``{...}`` component is
          capped at 255 characters individually.
        :param model_service_id: str
          Name of the model service within the parent schema. The name must not contain periods, spaces,
          forward slashes, percent signs, or control characters, and it is stored in lowercase.

        :returns: :class:`ModelService`
        """

        body = model_service.as_dict()
        query = {}
        if model_service_id is not None:
            query["model_service_id"] = model_service_id
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/model-services", query=query, body=body, headers=headers)
        return ModelService.from_dict(res)

    def create_skill(self, skill: Skill, parent: str, skill_id: str) -> Skill:
        """Creates a skill in a Unity Catalog schema and provisions its managed bundle storage. Specify its name
        in ``skill_id``. The request contains an optional comment but no bundle bytes.

        To publish a skill:

        1. Call CreateSkill to create the skill in Unity Catalog.
        2. Upload every bundle file, including ``SKILL.md`` at the bundle root, with the Files API: ``PUT
           /api/2.0/fs/files/Skills/{catalog}/{schema}/{skill}/{file_path}``. The CreateSkill caller owns the
           skill and can upload. Other callers need ``READ_VOLUME`` and ``WRITE_VOLUME`` on the skill.
        3. Call FinalizeSkill to validate ``SKILL.md`` and set the skill's ``bundle_name`` and ``description``
           from its frontmatter ``name`` and ``description``.

        You must be the owner of the parent schema or have ``CREATE_VOLUME`` and ``USE_SCHEMA`` on it, plus
        ``USE_CATALOG`` on the parent catalog.

        :param skill: :class:`Skill`
          The skill to create. ``comment`` is the only accepted client input and may be omitted. CreateSkill
          rejects ``owner``; use UpdateSkill with ``owner`` in the ``update_mask`` to transfer ownership. Do
          not set ``name``; the server derives it from ``parent`` and ``skill_id``.
        :param parent: str
          Name of the parent schema. Format: ``schemas/{catalog}.{schema}``. Each ``{...}`` component is
          capped at 255 characters individually.
        :param skill_id: str
          Name of the skill within the parent schema. The name must not contain periods, spaces, forward
          slashes, percent signs, or control characters, and it is stored in lowercase. It is independent of
          the bundle name read from SKILL.md.

        :returns: :class:`Skill`
        """

        body = skill.as_dict()
        query = {}
        if parent is not None:
            query["parent"] = parent
        if skill_id is not None:
            query["skill_id"] = skill_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/skills", query=query, body=body, headers=headers)
        return Skill.from_dict(res)

    def delete_mcp_service(self, name: str, *, etag: Optional[str] = None):
        """Deletes the MCP service identified by its resource name. Optionally supply an ``etag`` to make the
        delete conditional on the MCP service not having changed since it was read.

        You must be the owner of the MCP service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``. Each
          ``{...}`` component is capped at 255 characters individually.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the delete succeeds only if the
          resource has not changed. Leave unset for an unconditional delete. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/{name}", query=query, headers=headers)

    def delete_mcp_service_user_mapped_credential(self, name: str) -> DeleteMcpServiceUserMappedCredentialResponse:
        """Revokes (deletes) the caller's per-user OAuth credential for an MCP service (logout).

        You must be the owner of the MCP service or have ``EXECUTE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``.

        :returns: :class:`DeleteMcpServiceUserMappedCredentialResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("DELETE", f"/api/2.1/unity-catalog/{name}/user-credentials", headers=headers)
        return DeleteMcpServiceUserMappedCredentialResponse.from_dict(res)

    def delete_model_provider_service(self, name: str, *, etag: Optional[str] = None):
        """Deletes the model provider service identified by its resource name. Optionally supply an ``etag`` to
        make the delete conditional on the model provider service not having changed since it was read.

        You must be the owner of the model provider service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on
        the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the model provider service. Format:
          ``model-provider-services/{catalog}.{schema}.{model_provider_service}``. Each ``{...}`` component is
          capped at 255 characters individually.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the delete succeeds only if the
          resource has not changed. Leave unset for an unconditional delete. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/{name}", query=query, headers=headers)

    def delete_model_service(self, name: str, *, etag: Optional[str] = None):
        """Deletes the model service identified by its resource name. Optionally supply an ``etag`` to make the
        delete conditional on the model service not having changed since it was read.

        You must be the owner of the model service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on the
        parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the model service. Format: ``model-services/{catalog}.{schema}.{model_service}``.
          Each ``{...}`` component is capped at 255 characters individually.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the delete succeeds only if the
          resource has not changed. Leave unset for an unconditional delete. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/{name}", query=query, headers=headers)

    def delete_skill(self, name: str, *, etag: Optional[str] = None):
        """Deletes the skill identified by its resource name and makes its managed bundle path unavailable.
        Managed bundle data is deleted asynchronously. Optionally supply an ``etag`` to make the delete
        conditional on the skill not having changed since it was read.

        You must be the owner of the skill or have ``MANAGE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Full resource name of the skill. Format: ``skills/{catalog}.{schema}.{skill}``. Each ``{...}``
          component is capped at 255 characters individually.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the delete succeeds only if the
          resource has not changed. Leave unset for an unconditional delete. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.


        """

        query = {}
        if etag is not None:
            query["etag"] = etag
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/{name}", query=query, headers=headers)

    def finalize_skill(self, name: str) -> Skill:
        """Finalizes a skill after its bundle files are uploaded or changed through the Files API. Call it again
        after every bundle change. This method reads SKILL.md through the Files API using the caller's
        authorization. Its YAML frontmatter must contain an agentskills.io-compliant ``name`` and a nonblank
        ``description`` within the configured UTF-8 byte limit. On success, it replaces ``bundle_name`` and
        ``description``; refreshes ``finalize_time``, ``update_time``, and ``updated_by``; and returns the
        updated skill. ``comment`` is preserved. Re-finalization uses the latest SKILL.md and is
        last-write-wins without an etag precondition. Validation failures do not change metadata.

        You must be the owner of the skill or have ``READ_VOLUME`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Full resource name of the skill. Format: ``skills/{catalog}.{schema}.{skill}``. Each ``{...}``
          component is capped at 255 characters individually.

        :returns: :class:`Skill`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.1/unity-catalog/{name}/finalize", headers=headers)
        return Skill.from_dict(res)

    def get_mcp_service(self, name: str) -> McpService:
        """Returns the MCP service identified by its resource name.

        You must be the owner of the MCP service or have ``EXECUTE``, ``READ_METADATA``, or ``MANAGE`` on it,
        plus ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``. Each
          ``{...}`` component is capped at 255 characters individually.

        :returns: :class:`McpService`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/{name}", headers=headers)
        return McpService.from_dict(res)

    def get_mcp_service_user_mapped_credential(self, name: str) -> McpServiceUserMappedCredential:
        """Returns the caller's per-user OAuth login state for an MCP service. Read ``provisioning_info.state``:
        ``ACTIVE`` means the caller is logged in and the credential is usable; any other state (for example a
        failed or still-provisioning login) means the login has not completed and the caller should log in
        again. If the caller has no credential yet, the RPC returns ``NOT_FOUND``.

        You must be the owner of the MCP service or have ``EXECUTE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``.

        :returns: :class:`McpServiceUserMappedCredential`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/{name}/user-credentials", headers=headers)
        return McpServiceUserMappedCredential.from_dict(res)

    def get_model_provider_service(self, name: str) -> ModelProviderService:
        """Returns the model provider service identified by its resource name.

        You must be the owner of the model provider service or have ``EXECUTE``, ``READ_METADATA``, or
        ``MANAGE`` on it, plus ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the model provider service. Format:
          ``model-provider-services/{catalog}.{schema}.{model_provider_service}``. Each ``{...}`` component is
          capped at 255 characters individually.

        :returns: :class:`ModelProviderService`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/{name}", headers=headers)
        return ModelProviderService.from_dict(res)

    def get_model_service(self, name: str) -> ModelService:
        """Returns the model service identified by its resource name.

        You must be the owner of the model service or have ``EXECUTE``, ``READ_METADATA``, or ``MANAGE`` on
        it, plus ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the model service. Format: ``model-services/{catalog}.{schema}.{model_service}``.
          Each ``{...}`` component is capped at 255 characters individually.

        :returns: :class:`ModelService`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/{name}", headers=headers)
        return ModelService.from_dict(res)

    def get_skill(self, name: str) -> Skill:
        """Returns the skill identified by its resource name.

        You must be the owner of the skill or have ``READ_VOLUME``, ``READ_METADATA``, or ``MANAGE`` on it,
        plus ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Full resource name of the skill. Format: ``skills/{catalog}.{schema}.{skill}``. Each ``{...}``
          component is capped at 255 characters individually.

        :returns: :class:`Skill`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/{name}", headers=headers)
        return Skill.from_dict(res)

    def list_mcp_services(
        self,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        parent: Optional[str] = None,
        view: Optional[ListMcpServicesRequestView] = None,
    ) -> Iterator[McpService]:
        """Lists the MCP services in a Unity Catalog schema. Provide ``parent`` as
        ``schemas/{catalog}.{schema}``. Results are paginated; pass the returned ``next_page_token`` to fetch
        subsequent pages.

        Requires ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema. Only MCP
        services the caller can access (as owner or through ``EXECUTE``, ``READ_METADATA``, or ``MANAGE``) are
        returned.

        :param page_size: int (optional)
          Maximum number of MCP services to return. Defaults to 200 when unset or 0; the maximum is 1000 for
          ``view = BASIC`` and 200 for ``view = FULL``. Use ``page_token`` to retrieve additional pages.
        :param page_token: str (optional)
          Opaque pagination token from the previous response.
        :param parent: str (optional)
          Parent schema to list within, in the form ``schemas/{catalog}.{schema}``. Required. Each ``{...}``
          component is capped at 255 characters individually.
        :param view: :class:`ListMcpServicesRequestView` (optional)
          Fields to return for each service. ``FULL`` includes source-connection details and rate-limit
          principal names. ``BASIC`` omits the source connection and omits principal names from rate limits.
          Defaults to ``BASIC`` when unset.

        :returns: Iterator over :class:`McpService`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/mcp-services", query=query, headers=headers)
            if "mcp_services" in json:
                for v in json["mcp_services"]:
                    yield McpService.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_model_provider_services(
        self,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        parent: Optional[str] = None,
        view: Optional[ListModelProviderServicesRequestView] = None,
    ) -> Iterator[ModelProviderService]:
        """Lists the model provider services in a Unity Catalog schema. Provide ``parent`` as
        ``schemas/{catalog}.{schema}``. Results are paginated; pass the returned ``next_page_token`` to fetch
        subsequent pages.

        Requires ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema. Only model
        provider services the caller can access (as owner or through ``EXECUTE``, ``READ_METADATA``, or
        ``MANAGE``) are returned.

        :param page_size: int (optional)
          Maximum number of provider services to return. Defaults to 200 when unset or 0; the maximum is 1000
          for ``view = BASIC`` and 200 for ``view = FULL``. Use ``page_token`` to retrieve additional pages.
        :param page_token: str (optional)
          Opaque pagination token from the previous response.
        :param parent: str (optional)
          Parent schema to list within, in the form ``schemas/{catalog}.{schema}``. Required. Each ``{...}``
          component is capped at 255 characters individually.
        :param view: :class:`ListModelProviderServicesRequestView` (optional)
          Fields to return for each service. ``FULL`` includes resolved service-credential and inference-table
          details and rate-limit principal names. ``BASIC`` omits those details and principal names from rate
          limits. Defaults to ``BASIC`` when unset.

        :returns: Iterator over :class:`ModelProviderService`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/model-provider-services", query=query, headers=headers)
            if "model_provider_services" in json:
                for v in json["model_provider_services"]:
                    yield ModelProviderService.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_model_services(
        self,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        parent: Optional[str] = None,
        view: Optional[ListModelServicesRequestView] = None,
    ) -> Iterator[ModelService]:
        """Lists the model services in a Unity Catalog schema. Provide ``parent`` as
        ``schemas/{catalog}.{schema}``. Results are paginated; pass the returned ``next_page_token`` to fetch
        subsequent pages.

        Requires ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema. Only model
        services the caller can access (as owner or through ``EXECUTE``, ``READ_METADATA``, or ``MANAGE``) are
        returned by default.

        :param page_size: int (optional)
          Maximum number of model services to return. Defaults to 200 when unset or 0; the maximum is 1000 for
          ``view = BASIC`` and 200 for ``view = FULL``. Use ``page_token`` to retrieve additional pages.
        :param page_token: str (optional)
          Opaque pagination token from the previous response.
        :param parent: str (optional)
          Parent schema to list within, in the form ``schemas/{catalog}.{schema}``. Required. Each ``{...}``
          component is capped at 255 characters individually.
        :param view: :class:`ListModelServicesRequestView` (optional)
          Fields to return for each service. ``FULL`` includes destinations, inference-table details, and
          rate-limit principal names. ``BASIC`` omits destinations and inference-table details and omits
          principal names from rate limits. Defaults to ``BASIC`` when unset.

        :returns: Iterator over :class:`ModelService`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        if view is not None:
            query["view"] = view.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/model-services", query=query, headers=headers)
            if "model_services" in json:
                for v in json["model_services"]:
                    yield ModelService.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_skills(
        self, parent: str, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[Skill]:
        """Lists skills in a Unity Catalog schema. Provide ``parent`` as ``schemas/{catalog}.{schema}``. Results
        are paginated; pass the returned ``next_page_token`` to fetch subsequent pages.

        Requires ``USE_CATALOG`` on the parent catalog and ``USE_SCHEMA`` on the parent schema. Only skills
        the caller can access as owner or through ``READ_VOLUME``, ``READ_METADATA``, or ``MANAGE`` are
        returned.

        :param parent: str
          Name of the parent schema. Format: ``schemas/{catalog}.{schema}``. Each ``{...}`` component is
          capped at 255 characters individually. Required: skill listing is schema-scoped, so ``parent`` must
          be set; an unset or empty ``parent`` is rejected with INVALID_PARAMETER_VALUE.
        :param page_size: int (optional)
          Maximum number of skills to return. Defaults to 200 when unset or 0; the maximum is 200. Use
          ``page_token`` to retrieve additional pages.
        :param page_token: str (optional)
          Opaque pagination token from a previous request.

        :returns: Iterator over :class:`Skill`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/skills", query=query, headers=headers)
            if "skills" in json:
                for v in json["skills"]:
                    yield Skill.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_mcp_service(
        self, name: str, mcp_service: McpService, update_mask: FieldMask, *, etag: Optional[str] = None
    ) -> McpService:
        """Updates an MCP service. Only the fields named in ``update_mask`` are changed; the resource name is
        immutable. Optionally supply an ``etag`` to make the update conditional on the MCP service not having
        changed since it was read.

        You must be the owner of the MCP service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on the parent
        catalog and ``USE_SCHEMA`` on the parent schema. When changing ``config.source_connection.name``, the
        MCP service owner must also have ``USE_CONNECTION`` on the new connection.

        :param name: str
          Resource name of the MCP service. Format: ``mcp-services/{catalog}.{schema}.{mcp_service}``. Each
          ``{...}`` component is capped at 255 characters individually. The server derives the name on Create
          from ``parent`` and ``mcp_service_id``; it is required and immutable on Update, Get, and Delete.
        :param mcp_service: :class:`McpService`
          The MCP service with the updated field values. ``name`` identifies the resource
          (``mcp-services/{catalog}.{schema}.{mcp_service}``); only fields listed in ``update_mask`` are
          applied.
        :param update_mask: FieldMask
          Fields to update. Use ``config`` to replace the entire configuration. The replacement must include
          every required field; any optional field you omit is cleared. To preserve sibling fields, use one or
          more granular paths: ``comment``, ``config.source_connection.name``,
          ``config.include_tool_selectors``, or ``config.rate_limits``.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the update succeeds only if the
          resource has not changed. Leave unset for an unconditional update. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.

        :returns: :class:`McpService`
        """

        body = mcp_service.as_dict()
        query = {}
        if etag is not None:
            query["etag"] = etag
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/{name}", query=query, body=body, headers=headers)
        return McpService.from_dict(res)

    def update_model_provider_service(
        self,
        name: str,
        model_provider_service: ModelProviderService,
        update_mask: FieldMask,
        *,
        etag: Optional[str] = None,
    ) -> ModelProviderService:
        """Updates a model provider service. Only the fields named in ``update_mask`` are changed; the resource
        name and provider type are immutable. Optionally supply an ``etag`` to make the update conditional on
        the model provider service not having changed since it was read.

        You must be the owner of the model provider service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on
        the parent catalog and ``USE_SCHEMA`` on the parent schema.

        Updating ``config.provider`` cannot change the provider type. Authentication mode changes require
        feature availability and support for both modes on the selected provider.

        :param name: str
          Resource name of the provider service. Format:
          ``model-provider-services/{catalog}.{schema}.{model_provider_service}``. Each ``{...}`` component is
          capped at 255 characters individually. The server derives the name on Create from ``parent`` and
          ``model_provider_service_id``; it is required and immutable on Update, Get, and Delete.
        :param model_provider_service: :class:`ModelProviderService`
          The model provider service with the updated field values. ``name`` identifies the resource
          (``model-provider-services/{catalog}.{schema}.{model_provider_service}``); only fields listed in
          ``update_mask`` are applied.
        :param update_mask: FieldMask
          Fields to update. Use ``config`` to replace the configuration's supported fields. The replacement
          must include every required field. Omitted optional fields in the published schema are cleared,
          except for the authentication binding described below. To preserve sibling fields, use granular
          paths: ``comment``; ``config.provider`` to replace the active provider-specific value (for example,
          ``config.openai``; the mask path remains ``config.provider``); ``config.allow_all_targets``,
          ``config.targets``, ``config.forward_headers``, ``config.forward_query_parameters``,
          ``config.forward_unmanaged_paths``, ``config.rate_limits``,
          ``config.pricing.default_discount_basis_points``, or ``config.inference_table``. For a pricing
          update, an explicitly empty ``pricing`` object clears the discount but retains the object; omitting
          ``pricing`` clears it. ``config.pricing`` is not a supported mask path. The provider type is
          immutable. A ``config`` or ``config.provider`` replacement that carries no authentication material
          preserves the existing authentication binding; input-only plaintext does not need to be read back
          and re-sent.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the update succeeds only if the
          resource has not changed. Leave unset for an unconditional update. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.

        :returns: :class:`ModelProviderService`
        """

        body = model_provider_service.as_dict()
        query = {}
        if etag is not None:
            query["etag"] = etag
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/{name}", query=query, body=body, headers=headers)
        return ModelProviderService.from_dict(res)

    def update_model_service(
        self, name: str, model_service: ModelService, update_mask: FieldMask, *, etag: Optional[str] = None
    ) -> ModelService:
        """Updates a model service. Only the fields named in ``update_mask`` are changed; the resource name is
        immutable. Optionally supply an ``etag`` to make the update conditional on the model service not
        having changed since it was read.

        You must be the owner of the model service or have ``MANAGE`` on it, plus ``USE_CATALOG`` on the
        parent catalog and ``USE_SCHEMA`` on the parent schema. When changing destinations, both you and the
        model service owner need ``USE_CATALOG`` and ``USE_SCHEMA`` on each destination's parent and
        ``EXECUTE`` on the referenced Unity Catalog model or model provider service. A provisioned-throughput
        destination additionally requires ``CAN_MANAGE`` for you and ``CAN_QUERY`` for the model service
        owner. Adding an inference table additionally requires ``CREATE_TABLE``.

        :param name: str
          Resource name of the model service. Format: ``model-services/{catalog}.{schema}.{model_service}``.
          Each ``{...}`` component is capped at 255 characters individually. The server derives the name on
          Create from ``parent`` and ``model_service_id``; it is required and immutable on Update, Get, and
          Delete.
        :param model_service: :class:`ModelService`
          The model service with the updated field values. ``name`` identifies the resource
          (``model-services/{catalog}.{schema}.{model_service}``); only fields listed in ``update_mask`` are
          applied.
        :param update_mask: FieldMask
          Fields to update. Use ``config`` to replace the configuration's supported fields. The replacement
          must include every required field. Omitted optional fields in the published schema are cleared. To
          preserve sibling fields, use one or more granular paths: ``comment``,
          ``config.routing.destinations``, ``config.routing.fallback.destinations``, ``config.rate_limits``,
          or ``config.inference_table``. Intermediate paths such as ``config.routing`` and
          ``config.routing.fallback`` are not supported.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the update succeeds only if the
          resource has not changed. Leave unset for an unconditional update. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.

        :returns: :class:`ModelService`
        """

        body = model_service.as_dict()
        query = {}
        if etag is not None:
            query["etag"] = etag
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/{name}", query=query, body=body, headers=headers)
        return ModelService.from_dict(res)

    def update_skill(self, name: str, skill: Skill, update_mask: FieldMask, *, etag: Optional[str] = None) -> Skill:
        """Updates a skill. Only fields named in ``update_mask`` are changed; currently ``comment`` is supported.
        The resource name is immutable. Optionally supply an ``etag`` to make the update conditional on the
        skill not having changed since it was read. Bundle files, grants, and tags are unchanged.

        To update the bundle, add, overwrite (``overwrite=true``), or delete files under
        ``/Skills/{catalog}/{schema}/{skill}/`` with the Files API, then call FinalizeSkill. Changing bundle
        files requires being the owner of the skill or having ``READ_VOLUME`` and ``WRITE_VOLUME`` on it;
        ``MANAGE`` does not grant access to bundle files.

        To call UpdateSkill, you must be the owner of the skill or have ``MANAGE`` on it, plus ``USE_CATALOG``
        on the parent catalog and ``USE_SCHEMA`` on the parent schema.

        :param name: str
          Resource name of the skill. Format: ``skills/{catalog}.{schema}.{skill}``. Each ``{...}`` component
          is capped at 255 characters individually. The server derives the name on Create from ``parent`` and
          ``skill_id``; it is required and immutable on Update, Get, and Delete.
        :param skill: :class:`Skill`
          The skill with the updated field values. ``name`` identifies the resource
          (``skills/{catalog}.{schema}.{skill}``); only fields listed in ``update_mask`` are applied.
        :param update_mask: FieldMask
          Comma-separated list of ``skill`` fields to update. ``comment`` is the only field that can be
          updated.
        :param etag: str (optional)
          Optimistic concurrency token from the most recent read. When set, the update succeeds only if the
          resource has not changed. Leave unset for an unconditional update. For REST requests, URL-encode the
          base64 string returned by the API when setting the ``etag`` query parameter.

        :returns: :class:`Skill`
        """

        body = skill.as_dict()
        query = {}
        if etag is not None:
            query["etag"] = etag
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/{name}", query=query, body=body, headers=headers)
        return Skill.from_dict(res)


class ArtifactAllowlistsAPI:
    """In Databricks Runtime 13.3 and above, you can add libraries and init scripts to the ``allowlist`` in UC so
    that users can use these artifacts on compute configured with shared access mode."""

    def __init__(self, api_client):
        self._api = api_client

    def get(self, artifact_type: ArtifactType) -> ArtifactAllowlistInfo:
        """Get the artifact allowlist of a certain artifact type. The caller must be a metastore admin or have
        the **MANAGE ALLOWLIST** privilege on the metastore.

        :param artifact_type: :class:`ArtifactType`
          The artifact type of the allowlist.

        :returns: :class:`ArtifactAllowlistInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/artifact-allowlists/{artifact_type.value}", headers=headers)
        return ArtifactAllowlistInfo.from_dict(res)

    def update(
        self,
        artifact_type: ArtifactType,
        artifact_matchers: List[ArtifactMatcher],
        *,
        created_at: Optional[int] = None,
        created_by: Optional[str] = None,
        metastore_id: Optional[str] = None,
    ) -> ArtifactAllowlistInfo:
        """Set the artifact allowlist of a certain artifact type. The whole artifact allowlist is replaced with
        the new allowlist. The caller must be a metastore admin or have the **MANAGE ALLOWLIST** privilege on
        the metastore.

        :param artifact_type: :class:`ArtifactType`
          The artifact type of the allowlist.
        :param artifact_matchers: List[:class:`ArtifactMatcher`]
          A list of allowed artifact match patterns.
        :param created_at: int (optional)
          Time at which this artifact allowlist was set, in epoch milliseconds.
        :param created_by: str (optional)
          Username of the user who set the artifact allowlist.
        :param metastore_id: str (optional)
          Unique identifier of parent metastore.

        :returns: :class:`ArtifactAllowlistInfo`
        """

        body = {}
        if artifact_matchers is not None:
            body["artifact_matchers"] = [v.as_dict() for v in artifact_matchers]
        if created_at is not None:
            body["created_at"] = created_at
        if created_by is not None:
            body["created_by"] = created_by
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PUT", f"/api/2.1/unity-catalog/artifact-allowlists/{artifact_type.value}", body=body, headers=headers
        )
        return ArtifactAllowlistInfo.from_dict(res)


class CatalogsAPI:
    """A catalog is the first layer of Unity Catalog’s three-level namespace. It’s used to organize your data
    assets. Users can see all catalogs on which they have been assigned the USE_CATALOG data permission.

    In Unity Catalog, admins and data stewards manage users and their access to data centrally across all of
    the workspaces in a Databricks account. Users in different workspaces can share access to the same data,
    depending on privileges granted centrally in Unity Catalog."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        *,
        comment: Optional[str] = None,
        connection_name: Optional[str] = None,
        custom_max_retention_hours: Optional[int] = None,
        managed_encryption_settings: Optional[EncryptionSettings] = None,
        options: Optional[Dict[str, str]] = None,
        properties: Optional[Dict[str, str]] = None,
        provider_name: Optional[str] = None,
        share_name: Optional[str] = None,
        storage_root: Optional[str] = None,
    ) -> CatalogInfo:
        """Creates a new catalog instance in the parent metastore if the caller is a metastore admin or has the
        **CREATE_CATALOG** privilege.

        :param name: str
          The name of the catalog is stored in lowercase, can be at most 255 characters long, and cannot
          contain periods, spaces, forward slashes, or control characters.
        :param comment: str (optional)
          User-provided free-form text description.
        :param connection_name: str (optional)
          Naming a connection to an external data source creates a foreign catalog that mirrors a database in
          that source, which requires ownership of or the CREATE FOREIGN CATALOG privilege on the connection.
          Connection-specific settings, such as the database to mirror, go in options. The connection cannot
          be changed after creation.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the catalog remain recoverable for this number of hours before they are
          permanently purged. The value applies to standard catalogs only, must be 0 or within the range
          allowed for the metastore, and is inherited by schemas and tables that do not set their own value.
        :param managed_encryption_settings: :class:`EncryptionSettings` (optional)
          Customer-managed key (CMK) settings control the encryption at rest of the catalog's managed data.
        :param options: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param provider_name: str (optional)
          The Delta Sharing provider that owns the share must be named here, together with share_name, to
          create a Delta Sharing catalog that exposes the data of the share on a remote sharing server. The
          provider cannot be changed after creation.
        :param share_name: str (optional)
          The share under the Delta Sharing provider must be named here, together with provider_name, to
          create a Delta Sharing catalog. The share cannot be changed after creation.
        :param storage_root: str (optional)
          Managed tables and volumes in the catalog are stored under this storage root URL. The path must be
          inside an external location on which the caller has the CREATE MANAGED STORAGE privilege. If
          omitted, managed data is stored under the metastore's root storage location, which must then be
          configured. Delta Sharing catalogs cannot have a storage root.

        :returns: :class:`CatalogInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if connection_name is not None:
            body["connection_name"] = connection_name
        if custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = custom_max_retention_hours
        if managed_encryption_settings is not None:
            body["managed_encryption_settings"] = managed_encryption_settings.as_dict()
        if name is not None:
            body["name"] = name
        if options is not None:
            body["options"] = options
        if properties is not None:
            body["properties"] = properties
        if provider_name is not None:
            body["provider_name"] = provider_name
        if share_name is not None:
            body["share_name"] = share_name
        if storage_root is not None:
            body["storage_root"] = storage_root
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/catalogs", body=body, headers=headers)
        return CatalogInfo.from_dict(res)

    def delete(self, name: str, *, force: Optional[bool] = None):
        """Deletes the catalog that matches the supplied name. The caller must be a metastore admin or the owner
        of the catalog.

        :param name: str
          The name of the catalog.
        :param force: bool (optional)
          Force deletion even if the catalog is not empty.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/catalogs/{name}", query=query, headers=headers)

    def get(self, name: str, *, include_browse: Optional[bool] = None) -> CatalogInfo:
        """Gets the specified catalog in a metastore. The caller must be a metastore admin, the owner of the
        catalog, or a user that has the **USE_CATALOG** privilege set for their account.

        :param name: str
          The name of the catalog.
        :param include_browse: bool (optional)
          Whether to return the catalog when the principal can only access selective metadata for it through
          the BROWSE privilege. The response then has browse_only set to true.

        :returns: :class:`CatalogInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/catalogs/{name}", query=query, headers=headers)
        return CatalogInfo.from_dict(res)

    def list(
        self,
        *,
        include_browse: Optional[bool] = None,
        include_unbound: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[CatalogInfo]:
        """Gets an array of catalogs in the metastore. If the caller is the metastore admin, all catalogs will be
        retrieved. Otherwise, only catalogs owned by the caller (or for which the caller has the
        **USE_CATALOG** privilege) will be retrieved. There is no guarantee of a specific ordering of the
        elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param include_browse: bool (optional)
          Whether to include catalogs for which the principal can only access selective metadata through the
          BROWSE privilege. Such catalogs are returned with browse_only set to true.
        :param include_unbound: bool (optional)
          Whether to include catalogs not bound to the workspace. Effective only if the user has permission to
          update the catalog–workspace binding.
        :param max_results: int (optional)
          Maximum number of catalogs to return.

          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all valid catalogs are returned (not recommended).
          - Note: The number of returned catalogs might be less than the specified max_results size, even
            zero. The only definitive indication that no further catalogs can be fetched is when the
            next_page_token is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`CatalogInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        if include_unbound is not None:
            query["include_unbound"] = include_unbound
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/catalogs", query=query, headers=headers)
            if "catalogs" in json:
                for v in json["catalogs"]:
                    yield CatalogInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        name: str,
        *,
        comment: Optional[str] = None,
        custom_max_retention_hours: Optional[int] = None,
        enable_predictive_optimization: Optional[EnablePredictiveOptimization] = None,
        isolation_mode: Optional[CatalogIsolationMode] = None,
        managed_encryption_settings: Optional[EncryptionSettings] = None,
        new_name: Optional[str] = None,
        options: Optional[Dict[str, str]] = None,
        owner: Optional[str] = None,
        properties: Optional[Dict[str, str]] = None,
    ) -> CatalogInfo:
        """Updates the catalog that matches the supplied name. The caller must be either the owner of the
        catalog, or a metastore admin (when changing the owner field of the catalog).

        :param name: str
          The name of the catalog.
        :param comment: str (optional)
          User-provided free-form text description.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the catalog remain recoverable for this number of hours before they are
          permanently purged. The value applies to standard catalogs only, must be 0 or within the range
          allowed for the metastore, and is inherited by schemas and tables that do not set their own value.
        :param enable_predictive_optimization: :class:`EnablePredictiveOptimization` (optional)
          Whether predictive optimization is enabled for this catalog and the objects under it. Valid values
          are ENABLE, DISABLE, and INHERIT, where INHERIT applies the account-level setting. Standard catalogs
          start as INHERIT and other catalog types as DISABLE. It cannot be set when creating a catalog; use
          the update method instead.
        :param isolation_mode: :class:`CatalogIsolationMode` (optional)
          Whether the catalog is accessible from all workspaces attached to the metastore (OPEN) or only from
          the workspaces bound to it (ISOLATED). It cannot be set when creating a catalog; change it with the
          update method and manage the bound workspaces with the workspace bindings API. See
          `Workspace-catalog binding <https://docs.databricks.com/aws/en/catalogs/binding>`__.
        :param managed_encryption_settings: :class:`EncryptionSettings` (optional)
          Customer-managed key (CMK) settings control the encryption at rest of the catalog's managed data.
        :param new_name: str (optional)
          New name for the catalog.
        :param options: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param owner: str (optional)
          Username of current owner of catalog.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.

        :returns: :class:`CatalogInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = custom_max_retention_hours
        if enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = enable_predictive_optimization.value
        if isolation_mode is not None:
            body["isolation_mode"] = isolation_mode.value
        if managed_encryption_settings is not None:
            body["managed_encryption_settings"] = managed_encryption_settings.as_dict()
        if new_name is not None:
            body["new_name"] = new_name
        if options is not None:
            body["options"] = options
        if owner is not None:
            body["owner"] = owner
        if properties is not None:
            body["properties"] = properties
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/catalogs/{name}", body=body, headers=headers)
        return CatalogInfo.from_dict(res)


class ConnectionsAPI:
    """A connection represents an external data source for use within Databricks.

    Creating a connection object is the first step to managing external data sources within Unity Catalog. The
    second step is creating a data object (catalog, schema, or table) using the connection. Data objects
    derived from a connection can be written to or read from similar to other Unity Catalog data objects based
    on cloud storage. You can create different types of connections, and each connection has a unique set of
    configuration options to support credential management and other settings."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        connection_type: ConnectionType,
        options: Dict[str, str],
        *,
        comment: Optional[str] = None,
        environment_settings: Optional[EnvironmentSettings] = None,
        parent: Optional[str] = None,
        properties: Optional[Dict[str, str]] = None,
        read_only: Optional[bool] = None,
        secrets: Optional[Dict[str, str]] = None,
    ) -> ConnectionInfo:
        """Creates a new connection

        Creates a new connection to an external data source. It allows users to specify connection details and
        configurations for interaction with the external server.

        :param name: str
          Name of the connection.
        :param connection_type: :class:`ConnectionType`
          The type of external data source or service that the connection reaches. The connection type
          determines which keys are required in options and cannot be changed after creation.
        :param options: Dict[str,str]
          A map of key-value properties attached to the securable.
        :param comment: str (optional)
          User-provided free-form text description.
        :param environment_settings: :class:`EnvironmentSettings` (optional)
          Environment settings for the connection, such as the Java libraries that it needs and the
          environment version.
        :param parent: str (optional)
          Parent schema for schema-level connections, in format "schemas/{catalog}.{schema}". Absent for
          metastore-level (L1) connections.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param read_only: bool (optional)
          Whether the connection is read only. All connections are currently read only, so a value set on
          create or update is ignored.
        :param secrets: Dict[str,str] (optional)
          A map of option names to UC Secret references. Keys are connection option names (same as in
          OptionsKVPairs) and values are UC Secret fully qualified names.

        :returns: :class:`ConnectionInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if connection_type is not None:
            body["connection_type"] = connection_type.value
        if environment_settings is not None:
            body["environment_settings"] = environment_settings.as_dict()
        if name is not None:
            body["name"] = name
        if options is not None:
            body["options"] = options
        if parent is not None:
            body["parent"] = parent
        if properties is not None:
            body["properties"] = properties
        if read_only is not None:
            body["read_only"] = read_only
        if secrets is not None:
            body["secrets"] = secrets
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/connections", body=body, headers=headers)
        return ConnectionInfo.from_dict(res)

    def delete(self, name: str):
        """Deletes the connection that matches the supplied name.

        :param name: str
          The name of the connection to be deleted.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/connections/{name}", headers=headers)

    def get(self, name: str) -> ConnectionInfo:
        """Gets a connection from its name.

        :param name: str
          Name of the connection.

        :returns: :class:`ConnectionInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/connections/{name}", headers=headers)
        return ConnectionInfo.from_dict(res)

    def list(
        self, *, max_results: Optional[int] = None, page_token: Optional[str] = None, parent: Optional[str] = None
    ) -> Iterator[ConnectionInfo]:
        """List all connections.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param max_results: int (optional)
          Maximum number of connections to return.

          - If not set, all connections are returned (not recommended).
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param parent: str (optional)
          Optional. Parent schema filter for listing schema-level connections, in format
          "schemas/{catalog}.{schema}".

        :returns: Iterator over :class:`ConnectionInfo`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if parent is not None:
            query["parent"] = parent
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/connections", query=query, headers=headers)
            if "connections" in json:
                for v in json["connections"]:
                    yield ConnectionInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        name: str,
        options: Dict[str, str],
        *,
        environment_settings: Optional[EnvironmentSettings] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        secrets: Optional[Dict[str, str]] = None,
    ) -> ConnectionInfo:
        """Updates the connection that matches the supplied name. When options are provided, they replace the
        existing options of the connection, so include every key that the connection type requires.

        :param name: str
          Name of the connection.
        :param options: Dict[str,str]
          A map of key-value properties attached to the securable.
        :param environment_settings: :class:`EnvironmentSettings` (optional)
          Environment settings for the connection, such as the Java libraries that it needs and the
          environment version.
        :param new_name: str (optional)
          New name for the connection.
        :param owner: str (optional)
          Username of the current owner of the connection. The creator becomes the owner at creation, and
          ownership can be transferred on update.
        :param secrets: Dict[str,str] (optional)
          A map of option names to UC Secret references. Keys are connection option names (same as in
          OptionsKVPairs) and values are UC Secret fully qualified names.

        :returns: :class:`ConnectionInfo`
        """

        body = {}
        if environment_settings is not None:
            body["environment_settings"] = environment_settings.as_dict()
        if new_name is not None:
            body["new_name"] = new_name
        if options is not None:
            body["options"] = options
        if owner is not None:
            body["owner"] = owner
        if secrets is not None:
            body["secrets"] = secrets
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/connections/{name}", body=body, headers=headers)
        return ConnectionInfo.from_dict(res)


class CredentialsAPI:
    """A credential represents an authentication and authorization mechanism for accessing services on your cloud
    tenant. Each credential is subject to Unity Catalog access-control policies that control which users and
    groups can access the credential.

    To create credentials, you must be a Databricks account admin or have the ``CREATE SERVICE CREDENTIAL``
    privilege. The user who creates the credential can delegate ownership to another user or group to manage
    permissions on it."""

    def __init__(self, api_client):
        self._api = api_client

    def create_credential(
        self,
        name: str,
        *,
        aws_iam_role: Optional[AwsIamRole] = None,
        azure_managed_identity: Optional[AzureManagedIdentity] = None,
        azure_service_principal: Optional[AzureServicePrincipal] = None,
        comment: Optional[str] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccount] = None,
        purpose: Optional[CredentialPurpose] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
    ) -> CredentialInfo:
        """Creates a new credential. The type of credential to be created is determined by the **purpose** field,
        which should be either **SERVICE** or **STORAGE**.

        The caller must be a metastore admin or have the metastore privilege **CREATE_STORAGE_CREDENTIAL** for
        storage credentials, or **CREATE_SERVICE_CREDENTIAL** for service credentials.

        :param name: str
          The credential name. The name must be unique among storage and service credentials within the
          metastore.
        :param aws_iam_role: :class:`AwsIamRole` (optional)
          The AWS IAM role configuration.
        :param azure_managed_identity: :class:`AzureManagedIdentity` (optional)
          The Azure managed identity configuration.
        :param azure_service_principal: :class:`AzureServicePrincipal` (optional)
          The Azure service principal configuration.
        :param comment: str (optional)
          Comment associated with the credential.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccount` (optional)
          The Databricks managed GCP service account configuration.
        :param purpose: :class:`CredentialPurpose` (optional)
          Indicates the purpose of the credential.
        :param read_only: bool (optional)
          Whether the credential is usable only for read operations. Only applicable when purpose is
          **STORAGE**.
        :param skip_validation: bool (optional)
          Optional. Supplying true to this argument skips validation of the created set of credentials.

        :returns: :class:`CredentialInfo`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if azure_service_principal is not None:
            body["azure_service_principal"] = azure_service_principal.as_dict()
        if comment is not None:
            body["comment"] = comment
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if name is not None:
            body["name"] = name
        if purpose is not None:
            body["purpose"] = purpose.value
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/credentials", body=body, headers=headers)
        return CredentialInfo.from_dict(res)

    def delete_credential(self, name_arg: str, *, force: Optional[bool] = None):
        """Deletes a service or storage credential from the metastore. The caller must be an owner of the
        credential.

        :param name_arg: str
          Name of the credential.
        :param force: bool (optional)
          Force deletion even if there are dependent services (when purpose is **SERVICE**) or dependent
          external locations and external tables (when purpose is **STORAGE**).


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/credentials/{name_arg}", query=query, headers=headers)

    def generate_temporary_service_credential(
        self,
        credential_name: str,
        *,
        azure_options: Optional[GenerateTemporaryServiceCredentialAzureOptions] = None,
        gcp_options: Optional[GenerateTemporaryServiceCredentialGcpOptions] = None,
    ) -> TemporaryCredentials:
        """Returns a set of temporary credentials generated using the specified service credential. The caller
        must be a metastore admin or have the **ACCESS** privilege on the service credential.

        :param credential_name: str
          The name of the service credential used to generate a temporary credential
        :param azure_options: :class:`GenerateTemporaryServiceCredentialAzureOptions` (optional)
          Options for an Azure service credential. They are required when the service credential uses an Azure
          managed identity.
        :param gcp_options: :class:`GenerateTemporaryServiceCredentialGcpOptions` (optional)
          Options for a GCP service credential. They are required when the service credential uses a
          Databricks-managed GCP service account.

        :returns: :class:`TemporaryCredentials`
        """

        body = {}
        if azure_options is not None:
            body["azure_options"] = azure_options.as_dict()
        if credential_name is not None:
            body["credential_name"] = credential_name
        if gcp_options is not None:
            body["gcp_options"] = gcp_options.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/temporary-service-credentials", body=body, headers=headers)
        return TemporaryCredentials.from_dict(res)

    def get_credential(self, name_arg: str) -> CredentialInfo:
        """Gets a service or storage credential from the metastore. The caller must be a metastore admin, the
        owner of the credential, or have any permission on the credential.

        :param name_arg: str
          Name of the credential.

        :returns: :class:`CredentialInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/credentials/{name_arg}", headers=headers)
        return CredentialInfo.from_dict(res)

    def list_credentials(
        self,
        *,
        include_unbound: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        purpose: Optional[CredentialPurpose] = None,
    ) -> Iterator[CredentialInfo]:
        """Gets an array of credentials (as **CredentialInfo** objects).

        The array is limited to only the credentials that the caller has permission to access. If the caller
        is a metastore admin, retrieval of credentials is unrestricted. There is no guarantee of a specific
        ordering of the elements in the array.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param include_unbound: bool (optional)
          Whether to include credentials not bound to the workspace. Effective only if the user has permission
          to update the credential–workspace binding.
        :param max_results: int (optional)
          Maximum number of credentials to return.

          - If not set, the default max page size is used.
          - When set to a value greater than 0, the page length is the minimum of this value and a
            server-configured value.
          - When set to 0, the page length is set to a server-configured value (recommended).
          - When set to a value less than 0, an invalid parameter error is returned.
        :param page_token: str (optional)
          Opaque token to retrieve the next page of results.
        :param purpose: :class:`CredentialPurpose` (optional)
          Return only credentials for the specified purpose.

        :returns: Iterator over :class:`CredentialInfo`
        """

        query = {}
        if include_unbound is not None:
            query["include_unbound"] = include_unbound
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if purpose is not None:
            query["purpose"] = purpose.value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/credentials", query=query, headers=headers)
            if "credentials" in json:
                for v in json["credentials"]:
                    yield CredentialInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_credential(
        self,
        name_arg: str,
        *,
        aws_iam_role: Optional[AwsIamRole] = None,
        azure_managed_identity: Optional[AzureManagedIdentity] = None,
        azure_service_principal: Optional[AzureServicePrincipal] = None,
        comment: Optional[str] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccount] = None,
        force: Optional[bool] = None,
        isolation_mode: Optional[IsolationMode] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
    ) -> CredentialInfo:
        """Updates a service or storage credential on the metastore.

        The caller must be the owner of the credential or a metastore admin or have the ``MANAGE`` permission.
        If the caller is a metastore admin, only the **owner** field can be changed.

        :param name_arg: str
          Name of the credential.
        :param aws_iam_role: :class:`AwsIamRole` (optional)
          The AWS IAM role configuration.
        :param azure_managed_identity: :class:`AzureManagedIdentity` (optional)
          The Azure managed identity configuration.
        :param azure_service_principal: :class:`AzureServicePrincipal` (optional)
          The Azure service principal configuration.
        :param comment: str (optional)
          Comment associated with the credential.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccount` (optional)
          The Databricks managed GCP service account configuration.
        :param force: bool (optional)
          Force an update even if there are dependent services (when purpose is **SERVICE**) or dependent
          external locations and external tables (when purpose is **STORAGE**).
        :param isolation_mode: :class:`IsolationMode` (optional)
          Whether the current securable is accessible from all workspaces or a specific set of workspaces.
        :param new_name: str (optional)
          New name of credential.
        :param owner: str (optional)
          Username of current owner of credential.
        :param read_only: bool (optional)
          Whether the credential is usable only for read operations. Only applicable when purpose is
          **STORAGE**.
        :param skip_validation: bool (optional)
          Supply true to this argument to skip validation of the updated credential.

        :returns: :class:`CredentialInfo`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if azure_service_principal is not None:
            body["azure_service_principal"] = azure_service_principal.as_dict()
        if comment is not None:
            body["comment"] = comment
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if force is not None:
            body["force"] = force
        if isolation_mode is not None:
            body["isolation_mode"] = isolation_mode.value
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/credentials/{name_arg}", body=body, headers=headers)
        return CredentialInfo.from_dict(res)

    def validate_credential(
        self,
        *,
        aws_iam_role: Optional[AwsIamRole] = None,
        azure_managed_identity: Optional[AzureManagedIdentity] = None,
        credential_name: Optional[str] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccount] = None,
        external_location_name: Optional[str] = None,
        purpose: Optional[CredentialPurpose] = None,
        read_only: Optional[bool] = None,
        url: Optional[str] = None,
    ) -> ValidateCredentialResponse:
        """Validates a credential.

        For storage credentials (purpose is **STORAGE**), at least one of **external_location_name** and
        **url** need to be provided. If only one of them is provided, it will be used for validation. And if
        both are provided, the **url** will be used for validation, and **external_location_name** will be
        ignored when checking overlapping urls.

        The caller must be a metastore admin or the credential owner or have the required permission on the
        metastore and the credential (e.g., **CREATE_EXTERNAL_LOCATION** when purpose is **STORAGE**).

        :param aws_iam_role: :class:`AwsIamRole` (optional)
          Deprecated: create a credential and pass its credential_name instead.
        :param azure_managed_identity: :class:`AzureManagedIdentity` (optional)
          Deprecated: create a credential and pass its credential_name instead.
        :param credential_name: str (optional)
          Required. The name of an existing credential or long-lived cloud credential to validate.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccount` (optional)
          Deprecated: create a credential and pass its credential_name instead.
        :param external_location_name: str (optional)
          The name of an existing external location to validate. Only applicable for storage credentials
          (purpose is **STORAGE**.)
        :param purpose: :class:`CredentialPurpose` (optional)
          The purpose of the credential. This should only be used when the credential is specified.
        :param read_only: bool (optional)
          Whether the credential is only usable for read operations. Only applicable for storage credentials
          (purpose is **STORAGE**.)
        :param url: str (optional)
          The external location url to validate. Only applicable when purpose is **STORAGE**.

        :returns: :class:`ValidateCredentialResponse`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if credential_name is not None:
            body["credential_name"] = credential_name
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if external_location_name is not None:
            body["external_location_name"] = external_location_name
        if purpose is not None:
            body["purpose"] = purpose.value
        if read_only is not None:
            body["read_only"] = read_only
        if url is not None:
            body["url"] = url
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/validate-credentials", body=body, headers=headers)
        return ValidateCredentialResponse.from_dict(res)


class EntityTagAssignmentsAPI:
    """Tags are attributes that include keys and optional values that you can use to organize and categorize
    entities in Unity Catalog. Entity tagging is supported on catalogs, schemas, tables (including views),
    columns, and volumes. With these APIs, you can create, update, delete, and list tag assignments across
    Unity Catalog entities."""

    def __init__(self, api_client):
        self._api = api_client

    def create(self, tag_assignment: EntityTagAssignment) -> EntityTagAssignment:
        """Creates a tag assignment for an Unity Catalog entity.

        To add tags to Unity Catalog entities, you must own the entity or have the following privileges:

        - **APPLY TAG** on the entity
        - **USE SCHEMA** on the entity's parent schema
        - **USE CATALOG** on the entity's parent catalog

        To add a governed tag to Unity Catalog entities, you must also have the **ASSIGN** or **MANAGE**
        permission on the tag policy. See `Manage tag policy permissions
        <https://docs.databricks.com/aws/en/admin/tag-policies/manage-permissions>`__.

        :param tag_assignment: :class:`EntityTagAssignment`

        :returns: :class:`EntityTagAssignment`
        """

        body = tag_assignment.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/entity-tag-assignments", body=body, headers=headers)
        return EntityTagAssignment.from_dict(res)

    def delete(self, entity_type: str, entity_name: str, tag_key: str):
        """Deletes a tag assignment for an Unity Catalog entity by its key.

        To delete tags from Unity Catalog entities, you must own the entity or have the following privileges:

        - **APPLY TAG** on the entity
        - **USE_SCHEMA** on the entity's parent schema
        - **USE_CATALOG** on the entity's parent catalog

        To delete a governed tag from Unity Catalog entities, you must also have the **ASSIGN** or **MANAGE**
        permission on the tag policy. See `Manage tag policy permissions
        <https://docs.databricks.com/aws/en/admin/tag-policies/manage-permissions>`__.

        :param entity_type: str
          The type of the entity to which the tag is assigned.
        :param entity_name: str
          The fully qualified name of the entity to which the tag is assigned
        :param tag_key: str
          Required. The key of the tag to delete


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE",
            f"/api/2.1/unity-catalog/entity-tag-assignments/{entity_type}/{_escape_path_parameter(entity_name)}/tags/{_escape_path_parameter(tag_key)}",
            headers=headers,
        )

    def get(self, entity_type: str, entity_name: str, tag_key: str) -> EntityTagAssignment:
        """Gets a tag assignment for an Unity Catalog entity by tag key.

        :param entity_type: str
          The type of the entity to which the tag is assigned.
        :param entity_name: str
          The fully qualified name of the entity to which the tag is assigned
        :param tag_key: str
          Required. The key of the tag

        :returns: :class:`EntityTagAssignment`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.1/unity-catalog/entity-tag-assignments/{entity_type}/{_escape_path_parameter(entity_name)}/tags/{_escape_path_parameter(tag_key)}",
            headers=headers,
        )
        return EntityTagAssignment.from_dict(res)

    def list(
        self, entity_type: str, entity_name: str, *, max_results: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[EntityTagAssignment]:
        """List tag assignments for an Unity Catalog entity

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param entity_type: str
          The type of the entity to which the tag is assigned.
        :param entity_name: str
          The fully qualified name of the entity to which the tag is assigned
        :param max_results: int (optional)
          Optional. Maximum number of tag assignments to return in a single page
        :param page_token: str (optional)
          Optional. Pagination token to retrieve the next page of results

        :returns: Iterator over :class:`EntityTagAssignment`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/unity-catalog/entity-tag-assignments/{entity_type}/{_escape_path_parameter(entity_name)}/tags",
                query=query,
                headers=headers,
            )
            if "tag_assignments" in json:
                for v in json["tag_assignments"]:
                    yield EntityTagAssignment.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self, entity_type: str, entity_name: str, tag_key: str, tag_assignment: EntityTagAssignment, update_mask: str
    ) -> EntityTagAssignment:
        """Updates an existing tag assignment for an Unity Catalog entity.

        To update tags to Unity Catalog entities, you must own the entity or have the following privileges:

        - **APPLY TAG** on the entity
        - **USE SCHEMA** on the entity's parent schema
        - **USE CATALOG** on the entity's parent catalog

        To update a governed tag to Unity Catalog entities, you must also have the **ASSIGN** or **MANAGE**
        permission on the tag policy. See `Manage tag policy permissions
        <https://docs.databricks.com/aws/en/admin/tag-policies/manage-permissions>`__.

        :param entity_type: str
          The type of the entity to which the tag is assigned.
        :param entity_name: str
          The fully qualified name of the entity to which the tag is assigned
        :param tag_key: str
          The key of the tag
        :param tag_assignment: :class:`EntityTagAssignment`
        :param update_mask: str
          The field mask must be a single string, with multiple fields separated by commas (no spaces). The
          field path is relative to the resource object, using a dot (``.``) to navigate sub-fields (e.g.,
          ``author.given_name``). Specification of elements in sequence or map fields is not allowed, as only
          the entire collection field can be specified. Field names must exactly match the resource field
          names.

          A field mask of ``*`` indicates full replacement. It’s recommended to always explicitly list the
          fields being updated and avoid using ``*`` wildcards, as it can lead to unintended results if the
          API changes in the future.

        :returns: :class:`EntityTagAssignment`
        """

        body = tag_assignment.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH",
            f"/api/2.1/unity-catalog/entity-tag-assignments/{entity_type}/{_escape_path_parameter(entity_name)}/tags/{_escape_path_parameter(tag_key)}",
            query=query,
            body=body,
            headers=headers,
        )
        return EntityTagAssignment.from_dict(res)


class ExternalLineageAPI:
    """External Lineage APIs enable defining and managing lineage relationships between Databricks objects and
    external systems. These APIs allow users to capture data flows connecting Databricks tables, models, and
    file paths with external metadata objects.

    With these APIs, users can create, update, delete, and list lineage relationships with support for
    column-level mappings and custom properties."""

    def __init__(self, api_client):
        self._api = api_client

    def create_external_lineage_relationship(
        self, external_lineage_relationship: CreateRequestExternalLineage
    ) -> ExternalLineageRelationship:
        """Creates an external lineage relationship between a Databricks or external metadata object and another
        external metadata object.

        :param external_lineage_relationship: :class:`CreateRequestExternalLineage`

        :returns: :class:`ExternalLineageRelationship`
        """

        body = external_lineage_relationship.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/lineage-tracking/external-lineage", body=body, headers=headers)
        return ExternalLineageRelationship.from_dict(res)

    def delete_external_lineage_relationship(self, external_lineage_relationship: DeleteRequestExternalLineage):
        """Deletes an external lineage relationship between a Databricks or external metadata object and another
        external metadata object.

        :param external_lineage_relationship: :class:`DeleteRequestExternalLineage`
          The relationship to delete, identified by its ``source`` and ``target`` objects. Since this field is
          a query parameter, flatten the nested fields, for example
          ``external_lineage_relationship.source.table.name=main.sales.orders``.


        """

        query = {}
        if external_lineage_relationship is not None:
            query["external_lineage_relationship"] = external_lineage_relationship.as_dict()
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", "/api/2.0/lineage-tracking/external-lineage", query=query, headers=headers)

    def list_external_lineage_relationships(
        self,
        object_info: ExternalLineageObject,
        lineage_direction: LineageDirection,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[ExternalLineageInfo]:
        """Lists external lineage relationships of a Databricks object or external metadata given a supplied
        direction.

        :param object_info: :class:`ExternalLineageObject`
          The object to query external lineage relationships for. Since this field is a query parameter,
          please flatten the nested fields. For example, if the object is a table, the query parameter should
          look like: ``object_info.table.name=main.sales.customers``
        :param lineage_direction: :class:`LineageDirection`
          Direction of the relationships to return, relative to ``object_info``. ``UPSTREAM`` returns the
          relationships in which the object is the target, so each result describes a source; ``DOWNSTREAM``
          returns the relationships in which the object is the source, so each result describes a target.
        :param page_size: int (optional)
          Specifies the maximum number of external lineage relationships to return in a single response. The
          value must be less than or equal to 1000.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ExternalLineageInfo`
        """

        query = {}
        if lineage_direction is not None:
            query["lineage_direction"] = lineage_direction.value
        if object_info is not None:
            query["object_info"] = object_info.as_dict()
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/lineage-tracking/external-lineage", query=query, headers=headers)
            if "external_lineage_relationships" in json:
                for v in json["external_lineage_relationships"]:
                    yield ExternalLineageInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_external_lineage_relationship(
        self, external_lineage_relationship: UpdateRequestExternalLineage, update_mask: str
    ) -> ExternalLineageRelationship:
        """Updates an external lineage relationship between a Databricks or external metadata object and another
        external metadata object.

        :param external_lineage_relationship: :class:`UpdateRequestExternalLineage`
        :param update_mask: str
          The fields of the relationship to update. The field mask must be a single string, with multiple
          fields separated by commas (no spaces), for example ``columns,properties``. The ``source`` and
          ``target`` identify the relationship and cannot be changed.

        :returns: :class:`ExternalLineageRelationship`
        """

        body = external_lineage_relationship.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", "/api/2.0/lineage-tracking/external-lineage", query=query, body=body, headers=headers
        )
        return ExternalLineageRelationship.from_dict(res)


class ExternalLocationsAPI:
    """An external location is an object that combines a cloud storage path with a storage credential that
    authorizes access to the cloud storage path. Each external location is subject to Unity Catalog
    access-control policies that control which users and groups can access the credential. If a user does not
    have access to an external location in Unity Catalog, the request fails and Unity Catalog does not attempt
    to authenticate to your cloud tenant on the user’s behalf.

    Databricks recommends using external locations rather than using storage credentials directly.

    To create external locations, you must be a metastore admin or a user with the
    **CREATE_EXTERNAL_LOCATION** privilege."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        url: str,
        credential_name: str,
        *,
        comment: Optional[str] = None,
        effective_enable_file_events: Optional[bool] = None,
        effective_file_event_queue: Optional[FileEventQueue] = None,
        enable_file_events: Optional[bool] = None,
        encryption_details: Optional[EncryptionDetails] = None,
        fallback: Optional[bool] = None,
        file_event_queue: Optional[FileEventQueue] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
    ) -> ExternalLocationInfo:
        """Creates a new external location entry in the metastore. The caller must be a metastore admin or have
        the **CREATE_EXTERNAL_LOCATION** privilege on both the metastore and the associated storage
        credential.

        :param name: str
          Name of the external location.
        :param url: str
          URL of the cloud storage path that the external location points to, including the scheme (for
          example ``s3://``, ``abfss://``, or ``gs://``).
        :param credential_name: str
          Name of the storage credential used with this location.
        :param comment: str (optional)
          User-provided free-form text description.
        :param effective_enable_file_events: bool (optional)
          The effective value of ``enable_file_events`` after applying server-side defaults.
        :param effective_file_event_queue: :class:`FileEventQueue` (optional)
          The effective file event queue configuration after applying server-side defaults. Always populated
          when a queue is provisioned, regardless of whether the user explicitly set ``enable_file_events``.
          Use this field instead of ``file_event_queue`` for reading the actual queue state.
        :param enable_file_events: bool (optional)
          Whether to enable file events on this external location. Defaults to ``true``. Set to ``false`` to
          disable file events. The actual applied value may differ due to server-side defaults; check
          ``effective_enable_file_events`` for the effective state.
        :param encryption_details: :class:`EncryptionDetails` (optional)
          Encryption options that apply to clients connecting to cloud storage.
        :param fallback: bool (optional)
          Indicates whether fallback mode is enabled for this external location. When fallback mode is
          enabled, the access to the location falls back to cluster credentials if UC credentials are not
          sufficient.
        :param file_event_queue: :class:`FileEventQueue` (optional)
          File event queue settings. When ``enable_file_events`` is ``true``, exactly one of the queue options
          must be set. Must be omitted when ``enable_file_events`` is ``false``.
        :param read_only: bool (optional)
          Indicates whether the external location is read-only.
        :param skip_validation: bool (optional)
          Skips validation of the storage credential associated with the external location.

        :returns: :class:`ExternalLocationInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if credential_name is not None:
            body["credential_name"] = credential_name
        if effective_enable_file_events is not None:
            body["effective_enable_file_events"] = effective_enable_file_events
        if effective_file_event_queue is not None:
            body["effective_file_event_queue"] = effective_file_event_queue.as_dict()
        if enable_file_events is not None:
            body["enable_file_events"] = enable_file_events
        if encryption_details is not None:
            body["encryption_details"] = encryption_details.as_dict()
        if fallback is not None:
            body["fallback"] = fallback
        if file_event_queue is not None:
            body["file_event_queue"] = file_event_queue.as_dict()
        if name is not None:
            body["name"] = name
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        if url is not None:
            body["url"] = url
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/external-locations", body=body, headers=headers)
        return ExternalLocationInfo.from_dict(res)

    def delete(self, name: str, *, force: Optional[bool] = None):
        """Deletes the specified external location from the metastore. The caller must be the owner of the
        external location.

        :param name: str
          Name of the external location.
        :param force: bool (optional)
          Force deletion even if there are dependent external tables or mounts.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/external-locations/{name}", query=query, headers=headers)

    def get(self, name: str, *, include_browse: Optional[bool] = None) -> ExternalLocationInfo:
        """Gets an external location from the metastore. The caller must be either a metastore admin, the owner
        of the external location, or a user that has some privilege on the external location.

        :param name: str
          Name of the external location.
        :param include_browse: bool (optional)
          Whether to include external locations in the response for which the principal can only access
          selective metadata.

        :returns: :class:`ExternalLocationInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/external-locations/{name}", query=query, headers=headers)
        return ExternalLocationInfo.from_dict(res)

    def list(
        self,
        *,
        include_browse: Optional[bool] = None,
        include_unbound: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[ExternalLocationInfo]:
        """Gets an array of external locations (**ExternalLocationInfo** objects) from the metastore. The caller
        must be a metastore admin, the owner of the external location, or a user that has some privilege on
        the external location. There is no guarantee of a specific ordering of the elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param include_browse: bool (optional)
          Whether to include external locations in the response for which the principal can only access
          selective metadata.
        :param include_unbound: bool (optional)
          Whether to include external locations not bound to the workspace. Effective only if the user has
          permission to update the location–workspace binding.
        :param max_results: int (optional)
          Maximum number of external locations to return. If not set, all the external locations are returned
          (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ExternalLocationInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        if include_unbound is not None:
            query["include_unbound"] = include_unbound
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/external-locations", query=query, headers=headers)
            if "external_locations" in json:
                for v in json["external_locations"]:
                    yield ExternalLocationInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        name: str,
        *,
        comment: Optional[str] = None,
        credential_name: Optional[str] = None,
        effective_enable_file_events: Optional[bool] = None,
        effective_file_event_queue: Optional[FileEventQueue] = None,
        enable_file_events: Optional[bool] = None,
        encryption_details: Optional[EncryptionDetails] = None,
        fallback: Optional[bool] = None,
        file_event_queue: Optional[FileEventQueue] = None,
        force: Optional[bool] = None,
        isolation_mode: Optional[IsolationMode] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
        url: Optional[str] = None,
    ) -> ExternalLocationInfo:
        """Updates an external location in the metastore. The caller must be the owner of the external location,
        or be a metastore admin. In the second case, the admin can only update the name of the external
        location.

        :param name: str
          Name of the external location.
        :param comment: str (optional)
          User-provided free-form text description.
        :param credential_name: str (optional)
          Name of the storage credential used with this location.
        :param effective_enable_file_events: bool (optional)
          The effective value of ``enable_file_events`` after applying server-side defaults.
        :param effective_file_event_queue: :class:`FileEventQueue` (optional)
          The effective file event queue configuration after applying server-side defaults. Always populated
          when a queue is provisioned, regardless of whether the user explicitly set ``enable_file_events``.
          Use this field instead of ``file_event_queue`` for reading the actual queue state.
        :param enable_file_events: bool (optional)
          Whether to enable file events on this external location. Defaults to ``true``. Set to ``false`` to
          disable file events. The actual applied value may differ due to server-side defaults; check
          ``effective_enable_file_events`` for the effective state.
        :param encryption_details: :class:`EncryptionDetails` (optional)
          Encryption options that apply to clients connecting to cloud storage.
        :param fallback: bool (optional)
          Indicates whether fallback mode is enabled for this external location. When fallback mode is
          enabled, the access to the location falls back to cluster credentials if UC credentials are not
          sufficient.
        :param file_event_queue: :class:`FileEventQueue` (optional)
          File event queue settings. When ``enable_file_events`` is ``true``, exactly one of the queue options
          must be set. Must be omitted when ``enable_file_events`` is ``false``.
        :param force: bool (optional)
          Force update even if changing url invalidates dependent external tables or mounts.
        :param isolation_mode: :class:`IsolationMode` (optional)
          Whether the current securable is accessible from all workspaces or a specific set of workspaces.
          Cannot be set when creating an external location.
        :param new_name: str (optional)
          New name for the external location.
        :param owner: str (optional)
          The owner of the external location.
        :param read_only: bool (optional)
          Indicates whether the external location is read-only.
        :param skip_validation: bool (optional)
          Skips validation of the storage credential associated with the external location.
        :param url: str (optional)
          URL of the cloud storage path that the external location points to, including the scheme (for
          example ``s3://``, ``abfss://``, or ``gs://``).

        :returns: :class:`ExternalLocationInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if credential_name is not None:
            body["credential_name"] = credential_name
        if effective_enable_file_events is not None:
            body["effective_enable_file_events"] = effective_enable_file_events
        if effective_file_event_queue is not None:
            body["effective_file_event_queue"] = effective_file_event_queue.as_dict()
        if enable_file_events is not None:
            body["enable_file_events"] = enable_file_events
        if encryption_details is not None:
            body["encryption_details"] = encryption_details.as_dict()
        if fallback is not None:
            body["fallback"] = fallback
        if file_event_queue is not None:
            body["file_event_queue"] = file_event_queue.as_dict()
        if force is not None:
            body["force"] = force
        if isolation_mode is not None:
            body["isolation_mode"] = isolation_mode.value
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        if url is not None:
            body["url"] = url
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/external-locations/{name}", body=body, headers=headers)
        return ExternalLocationInfo.from_dict(res)


class ExternalMetadataAPI:
    """External Metadata objects enable customers to register and manage metadata about external systems within
    Unity Catalog.

    These APIs provide a standardized way to create, update, retrieve, list, and delete external metadata
    objects. Fine-grained authorization ensures that only users with appropriate permissions can view and
    manage external metadata objects."""

    def __init__(self, api_client):
        self._api = api_client

    def create_external_metadata(self, external_metadata: ExternalMetadata) -> ExternalMetadata:
        """Creates a new external metadata object in the parent metastore if the caller is a metastore admin or
        has the **CREATE_EXTERNAL_METADATA** privilege. Grants **BROWSE** to all account users upon creation
        by default.

        :param external_metadata: :class:`ExternalMetadata`

        :returns: :class:`ExternalMetadata`
        """

        body = external_metadata.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/lineage-tracking/external-metadata", body=body, headers=headers)
        return ExternalMetadata.from_dict(res)

    def delete_external_metadata(self, name: str):
        """Deletes the external metadata object that matches the supplied name. Every external lineage
        relationship in which the object is the source or the target is deleted with it. The caller must be a
        metastore admin, the owner of the external metadata object, or a user that has the **MANAGE**
        privilege.

        :param name: str
          Name of the external metadata object to delete.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/lineage-tracking/external-metadata/{name}", headers=headers)

    def get_external_metadata(self, name: str) -> ExternalMetadata:
        """Gets the specified external metadata object in a metastore. The caller must be a metastore admin, the
        owner of the external metadata object, or a user that has the **BROWSE** privilege.

        :param name: str
          Name of the external metadata object to get.

        :returns: :class:`ExternalMetadata`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/lineage-tracking/external-metadata/{name}", headers=headers)
        return ExternalMetadata.from_dict(res)

    def list_external_metadata(
        self, *, page_size: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[ExternalMetadata]:
        """Gets an array of external metadata objects in the metastore. If the caller is the metastore admin, all
        external metadata objects will be retrieved. Otherwise, only external metadata objects that the caller
        has **BROWSE** on will be retrieved. There is no guarantee of a specific ordering of the elements in
        the array.

        :param page_size: int (optional)
          Specifies the maximum number of external metadata objects to return in a single response. The value
          must be less than or equal to 1000. Defaults to 1000 when omitted.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ExternalMetadata`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/lineage-tracking/external-metadata", query=query, headers=headers)
            if "external_metadata" in json:
                for v in json["external_metadata"]:
                    yield ExternalMetadata.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_external_metadata(
        self, name: str, external_metadata: ExternalMetadata, update_mask: str
    ) -> ExternalMetadata:
        """Updates the external metadata object that matches the supplied name. The caller can only update either
        the owner or other metadata fields in one request. The caller must be a metastore admin, the owner of
        the external metadata object, or a user that has the **MODIFY** privilege. If the caller is updating
        the owner, they must also have the **MANAGE** privilege.

        :param name: str
          Name of the external metadata object. The name is unique within the metastore, must follow the
          `Unity Catalog naming requirements
          <https://docs.databricks.com/aws/en/data-governance/unity-catalog/requirements#naming-requirements>`__,
          and is stored in lowercase. It cannot be changed after creation, and external lineage relationships
          refer to the object by this name.
        :param external_metadata: :class:`ExternalMetadata`
        :param update_mask: str
          Comma-separated list of the fields to update, for example ``description,properties``. Only the
          listed fields change. The other fields keep their current values. The mask must not be empty.

        :returns: :class:`ExternalMetadata`
        """

        body = external_metadata.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.0/lineage-tracking/external-metadata/{name}", query=query, body=body, headers=headers
        )
        return ExternalMetadata.from_dict(res)


class FunctionsAPI:
    """Functions implement User-Defined Functions (UDFs) in Unity Catalog.

    The function implementation can be any SQL expression or Query, and it can be invoked wherever a table
    reference is allowed in a query. In Unity Catalog, a function resides at the same level as a table, so it
    can be referenced with the form **catalog_name**.**schema_name**.**function_name**."""

    def __init__(self, api_client):
        self._api = api_client

    def create(self, function_info: CreateFunction) -> FunctionInfo:
        """**WARNING: This API is experimental and will change in future versions**

        Creates a new function

        The user must have the following permissions in order for the function to be created:

        - **USE_CATALOG** on the function's parent catalog
        - **USE_SCHEMA** and **CREATE_FUNCTION** on the function's parent schema

        :param function_info: :class:`CreateFunction`
          Partial **FunctionInfo** specifying the function to be created.

        :returns: :class:`FunctionInfo`
        """

        body = {}
        if function_info is not None:
            body["function_info"] = function_info.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/functions", body=body, headers=headers)
        return FunctionInfo.from_dict(res)

    def delete(self, name: str, *, force: Optional[bool] = None):
        """Deletes the function that matches the supplied name. For the deletion to succeed, the user must
        satisfy one of the following conditions:

        - Is the owner of the function's parent catalog
        - Is the owner of the function's parent schema and have the **USE_CATALOG** privilege on its parent
          catalog
        - Is the owner of the function itself and have both the **USE_CATALOG** privilege on its parent
          catalog and the **USE_SCHEMA** privilege on its parent schema

        :param name: str
          The fully-qualified name of the function (of the form
          **catalog_name**.**schema_name**.**function_name**).
        :param force: bool (optional)
          Force deletion even if the function is not empty.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {}

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/functions/{name}", query=query, headers=headers)

    def get(self, name: str, *, include_browse: Optional[bool] = None) -> FunctionInfo:
        """Gets a function from within a parent catalog and schema. For the fetch to succeed, the user must
        satisfy one of the following requirements:

        - Is a metastore admin
        - Is an owner of the function's parent catalog
        - Have the **USE_CATALOG** privilege on the function's parent catalog and be the owner of the function
        - Have the **USE_CATALOG** privilege on the function's parent catalog, the **USE_SCHEMA** privilege on
          the function's parent schema, and the **EXECUTE** privilege on the function itself

        :param name: str
          The fully-qualified name of the function (of the form
          **catalog_name**.**schema_name**.**function_name**).
        :param include_browse: bool (optional)
          Whether to include functions in the response for which the principal can only access selective
          metadata for

        :returns: :class:`FunctionInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/functions/{name}", query=query, headers=headers)
        return FunctionInfo.from_dict(res)

    def list(
        self,
        catalog_name: str,
        schema_name: str,
        *,
        include_browse: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[FunctionInfo]:
        """List functions within the specified parent catalog and schema. If the user is a metastore admin, all
        functions are returned in the output list. Otherwise, the user must have the **USE_CATALOG** privilege
        on the catalog and the **USE_SCHEMA** privilege on the schema, and the output list contains only
        functions for which either the user has the **EXECUTE** privilege or the user is the owner. There is
        no guarantee of a specific ordering of the elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param catalog_name: str
          Name of parent catalog for functions of interest.
        :param schema_name: str
          Parent schema of functions.
        :param include_browse: bool (optional)
          Whether to include functions in the response for which the principal can only access selective
          metadata for
        :param max_results: int (optional)
          Maximum number of functions to return. If not set, all the functions are returned (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`FunctionInfo`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_browse is not None:
            query["include_browse"] = include_browse
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/functions", query=query, headers=headers)
            if "functions" in json:
                for v in json["functions"]:
                    yield FunctionInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(self, name: str, *, owner: Optional[str] = None) -> FunctionInfo:
        """Updates the function that matches the supplied name. Only the owner of the function can be updated. If
        the user is not a metastore admin, the user must be a member of the group that is the new function
        owner.

        - Is a metastore admin
        - Is the owner of the function's parent catalog
        - Is the owner of the function's parent schema and has the **USE_CATALOG** privilege on its parent
          catalog
        - Is the owner of the function itself and has the **USE_CATALOG** privilege on its parent catalog as
          well as the **USE_SCHEMA** privilege on the function's parent schema.

        :param name: str
          The fully-qualified name of the function (of the form
          **catalog_name**.**schema_name**.**function_name**).
        :param owner: str (optional)
          Username of current owner of the function.

        :returns: :class:`FunctionInfo`
        """

        body = {}
        if owner is not None:
            body["owner"] = owner
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/functions/{name}", body=body, headers=headers)
        return FunctionInfo.from_dict(res)


class GrantsAPI:
    """In Unity Catalog, data is secure by default. Initially, users have no access to data in a metastore.
    Access can be granted by either a metastore admin, the owner of an object, or the owner of the catalog or
    schema that contains the object. Securable objects in Unity Catalog are hierarchical and privileges are
    inherited downward.

    This means that granting a privilege on the catalog automatically grants the privilege to all current and
    future objects within the catalog. Similarly, privileges granted on a schema are inherited by all current
    and future objects within that schema."""

    def __init__(self, api_client):
        self._api = api_client

    def get(
        self,
        securable_type: str,
        full_name: str,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        principal: Optional[str] = None,
    ) -> GetPermissionsResponse:
        """Gets the permissions for a securable. Does not include inherited permissions.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param securable_type: str
          Type of the securable, such as ``catalog``, ``schema``, ``table`` or ``volume``. The value is
          case-insensitive.
        :param full_name: str
          Full name of the securable. Tables, views, volumes and functions use the three-level name
          ``catalog.schema.object``; a metastore uses its metastore ID.
        :param max_results: int (optional)
          Specifies the maximum number of privileges to return (page length). Every PrivilegeAssignment
          present in a single page response is guaranteed to contain all the privileges granted on the
          requested Securable for the respective principal.

          If not set, all the permissions are returned. If set to

          - lesser than 0: invalid parameter error
          - 0: page length is set to a server configured value
          - lesser than 150 but greater than 0: invalid parameter error (this is to ensure that server is able
            to return at least one complete PrivilegeAssignment in a single page response)
          - greater than (or equal to) 150: page length is the minimum of this value and a server configured
            value
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param principal: str (optional)
          If provided, only the permissions for the specified principal (user or group) are returned.

        :returns: :class:`GetPermissionsResponse`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if principal is not None:
            query["principal"] = principal
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.1/unity-catalog/permissions/{securable_type}/{full_name}", query=query, headers=headers
        )
        return GetPermissionsResponse.from_dict(res)

    def get_effective(
        self,
        securable_type: str,
        full_name: str,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        principal: Optional[str] = None,
    ) -> EffectivePermissionsList:
        """Gets the effective permissions for a securable. Includes inherited permissions from any parent
        securables.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param securable_type: str
          Type of securable.
        :param full_name: str
          Full name of securable.
        :param max_results: int (optional)
          Specifies the maximum number of privileges to return (page length). Every
          EffectivePrivilegeAssignment present in a single page response is guaranteed to contain all the
          effective privileges granted on (or inherited by) the requested Securable for the respective
          principal.

          If not set, all the effective permissions are returned. If set to

          - lesser than 0: invalid parameter error
          - 0: page length is set to a server configured value
          - lesser than 150 but greater than 0: invalid parameter error (this is to ensure that server is able
            to return at least one complete EffectivePrivilegeAssignment in a single page response)
          - greater than (or equal to) 150: page length is the minimum of this value and a server configured
            value
        :param page_token: str (optional)
          Opaque token for the next page of results (pagination).
        :param principal: str (optional)
          If provided, only the effective permissions for the specified principal (user or group) are
          returned.

        :returns: :class:`EffectivePermissionsList`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if principal is not None:
            query["principal"] = principal
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.1/unity-catalog/effective-permissions/{securable_type}/{full_name}",
            query=query,
            headers=headers,
        )
        return EffectivePermissionsList.from_dict(res)

    def list(
        self,
        securable_type: str,
        full_name: str,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        principal: Optional[str] = None,
    ) -> Iterator[PrivilegeAssignment]:
        """Lists the privilege assignments for a securable. Does not include inherited privileges. Paginated
        version of Get Permissions API.

        :param securable_type: str
          Type of securable.
        :param full_name: str
          Full name of securable.
        :param page_size: int (optional)
          Specifies the maximum number of privilege assignments to return (page length). Every
          PrivilegeAssignment present in a single page response is guaranteed to contain all the privileges
          granted on the requested Securable for the respective principal.

          If not set, page length is the server configured value. If set to

          - lesser than 0: invalid parameter error
          - 0: page length is set to a server configured value
          - lesser than 150 but greater than 0: invalid parameter error (this is to ensure that server is able
            to return at least one complete PrivilegeAssignment in a single page response)
          - greater than (or equal to) 150: page length is the minimum of this value and a server configured
            value
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param principal: str (optional)
          If provided, only the permissions for the specified principal (user or group) are returned.

        :returns: Iterator over :class:`PrivilegeAssignment`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if principal is not None:
            query["principal"] = principal
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/unity-catalog/privilege-assignments/{securable_type}/{full_name}",
                query=query,
                headers=headers,
            )
            if "privilege_assignments" in json:
                for v in json["privilege_assignments"]:
                    yield PrivilegeAssignment.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_effective(
        self,
        securable_type: str,
        full_name: str,
        *,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        principal: Optional[str] = None,
    ) -> Iterator[EffectivePrivilegeAssignment]:
        """Lists the effective privilege assignments for a securable. Includes inherited privileges. Paginated
        version of Get Effective Permissions API.

        :param securable_type: str
          Type of securable.
        :param full_name: str
          Full name of securable.
        :param page_size: int (optional)
          Specifies the maximum number of privilege assignments to return (page length). Every
          EffectivePrivilegeAssignment present in a single page response is guaranteed to contain all the
          effective privileges granted on (or inherited by) the requested Securable for the respective
          principal.

          If not set, a server-configured default is used. If set to

          - lesser than 0: invalid parameter error
          - 0: page length is set to a server configured value
          - lesser than 150 but greater than 0: invalid parameter error (this is to ensure that server is able
            to return at least one complete EffectivePrivilegeAssignment in a single page response)
          - greater than (or equal to) 150: page length is the minimum of this value and a server configured
            value
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param principal: str (optional)
          If provided, only the effective permissions for the specified principal (user or group) are
          returned.

        :returns: Iterator over :class:`EffectivePrivilegeAssignment`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if principal is not None:
            query["principal"] = principal
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/unity-catalog/effective-privilege-assignments/{securable_type}/{full_name}",
                query=query,
                headers=headers,
            )
            if "effective_privilege_assignments" in json:
                for v in json["effective_privilege_assignments"]:
                    yield EffectivePrivilegeAssignment.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        securable_type: str,
        full_name: str,
        *,
        changes: Optional[List[PermissionsChange]] = None,
        omit_permissions_in_response: Optional[bool] = None,
    ) -> UpdatePermissionsResponse:
        """Updates the permissions for a securable.

        :param securable_type: str
          Type of the securable, such as ``catalog``, ``schema``, ``table`` or ``volume``. The value is
          case-insensitive.
        :param full_name: str
          Full name of the securable. Tables, views, volumes and functions use the three-level name
          ``catalog.schema.object``; a metastore uses its metastore ID.
        :param changes: List[:class:`PermissionsChange`] (optional)
          Array of permissions change objects.
        :param omit_permissions_in_response: bool (optional)
          Whether to omit the privilege assignments from the response. When false, the response lists all
          direct privilege assignments on the securable after the update.

        :returns: :class:`UpdatePermissionsResponse`
        """

        body = {}
        if changes is not None:
            body["changes"] = [v.as_dict() for v in changes]
        if omit_permissions_in_response is not None:
            body["omit_permissions_in_response"] = omit_permissions_in_response
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.1/unity-catalog/permissions/{securable_type}/{full_name}", body=body, headers=headers
        )
        return UpdatePermissionsResponse.from_dict(res)


class MetastoresAPI:
    """A metastore is the top-level container of objects in Unity Catalog. It stores data assets (tables and
    views) and the permissions that govern access to them. Databricks account admins can create metastores and
    assign them to Databricks workspaces to control which workloads use each metastore. For a workspace to use
    Unity Catalog, it must have a Unity Catalog metastore attached.

    Each metastore is configured with a root storage location in a cloud storage account. This storage
    location is used for metadata and managed tables data.

    NOTE: This metastore is distinct from the metastore included in Databricks workspaces created before Unity
    Catalog was released. If your workspace includes a legacy Hive metastore, the data in that metastore is
    available in a catalog named hive_metastore."""

    def __init__(self, api_client):
        self._api = api_client

    def assign(self, workspace_id: int, metastore_id: str, default_catalog_name: str):
        """Creates a new metastore assignment. If an assignment for the same **workspace_id** exists, it will be
        overwritten by the new **metastore_id** and **default_catalog_name**. The caller must be an account
        admin.

        :param workspace_id: int
          A workspace ID.
        :param metastore_id: str
          The unique ID of the metastore.
        :param default_catalog_name: str
          The name of the default catalog in the metastore. This field is deprecated. Please use "Default
          Namespace API" to configure the default catalog for a Databricks workspace.


        """

        body = {}
        if default_catalog_name is not None:
            body["default_catalog_name"] = default_catalog_name
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PUT", f"/api/2.1/unity-catalog/workspaces/{workspace_id}/metastore", body=body, headers=headers)

    def create(
        self,
        name: str,
        *,
        external_access_enabled: Optional[bool] = None,
        region: Optional[str] = None,
        storage_root: Optional[str] = None,
    ) -> MetastoreInfo:
        """Creates a new metastore based on a provided name and optional storage root path. By default (if the
        **owner** field is not set), the owner of the new metastore is the user calling the
        **createMetastore** API. If the **owner** field is set to the empty string (**""**), the ownership is
        assigned to the System User instead.

        :param name: str
          The user-specified name of the metastore.
        :param external_access_enabled: bool (optional)
          Whether to allow non-DBR clients to directly access entities under the metastore.
        :param region: str (optional)
          Cloud region which the metastore serves (e.g., ``us-west-2``, ``westus``).
        :param storage_root: str (optional)
          The storage root URL for metastore

        :returns: :class:`MetastoreInfo`
        """

        body = {}
        if external_access_enabled is not None:
            body["external_access_enabled"] = external_access_enabled
        if name is not None:
            body["name"] = name
        if region is not None:
            body["region"] = region
        if storage_root is not None:
            body["storage_root"] = storage_root
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/metastores", body=body, headers=headers)
        return MetastoreInfo.from_dict(res)

    def current(self) -> MetastoreAssignment:
        """Gets the metastore assignment for the workspace being accessed.


        :returns: :class:`MetastoreAssignment`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.1/unity-catalog/current-metastore-assignment", headers=headers)
        return MetastoreAssignment.from_dict(res)

    def delete(self, id: str, *, force: Optional[bool] = None):
        """Deletes a metastore. The caller must be a metastore admin.

        :param id: str
          Unique ID of the metastore.
        :param force: bool (optional)
          Force deletion even if the metastore is not empty. Default is false.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/metastores/{id}", query=query, headers=headers)

    def get(self, id: str) -> MetastoreInfo:
        """Gets a metastore that matches the supplied ID. The caller must be a metastore admin to retrieve this
        info.

        :param id: str
          Unique ID of the metastore.

        :returns: :class:`MetastoreInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/metastores/{id}", headers=headers)
        return MetastoreInfo.from_dict(res)

    def list(self, *, max_results: Optional[int] = None, page_token: Optional[str] = None) -> Iterator[MetastoreInfo]:
        """Gets an array of the available metastores (as **MetastoreInfo** objects). The caller must be an admin
        to retrieve this info. There is no guarantee of a specific ordering of the elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param max_results: int (optional)
          Maximum number of metastores to return.

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
          - If not set, all the metastores are returned (not recommended).
          - Note: The number of returned metastores might be less than the specified max_results size, even
            zero. The only definitive indication that no further metastores can be fetched is when the
            next_page_token is unset from the response.
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`MetastoreInfo`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/metastores", query=query, headers=headers)
            if "metastores" in json:
                for v in json["metastores"]:
                    yield MetastoreInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def summary(self) -> GetMetastoreSummaryResponse:
        """Gets information about a metastore. This summary includes the storage credential, the cloud vendor,
        the cloud region, and the global metastore ID.


        :returns: :class:`GetMetastoreSummaryResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", "/api/2.1/unity-catalog/metastore_summary", headers=headers)
        return GetMetastoreSummaryResponse.from_dict(res)

    def unassign(self, workspace_id: int, metastore_id: str):
        """Deletes a metastore assignment. The caller must be an account administrator.

        :param workspace_id: int
          A workspace ID.
        :param metastore_id: str
          Query for the ID of the metastore to delete.


        """

        query = {}
        if metastore_id is not None:
            query["metastore_id"] = metastore_id
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE", f"/api/2.1/unity-catalog/workspaces/{workspace_id}/metastore", query=query, headers=headers
        )

    def undrop_metastore_by_id(self, id: str) -> MetastoreInfo:
        """Restores a soft-deleted metastore identified by its ID. The caller must be an account admin. A
        metastore may be eligible for restoration for up to five days after deletion. Restoration may become
        unavailable earlier once permanent deletion begins. Returns the restored metastore.

        :param id: str
          Required. Id of the metastore to undrop.

        :returns: :class:`MetastoreInfo`
        """

        body = {}
        if id is not None:
            body["id"] = id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/metastores:undropById", body=body, headers=headers)
        return MetastoreInfo.from_dict(res)

    def update(
        self,
        id: str,
        *,
        delta_sharing_organization_name: Optional[str] = None,
        delta_sharing_recipient_token_lifetime_in_seconds: Optional[int] = None,
        delta_sharing_scope: Optional[DeltaSharingScopeEnum] = None,
        external_access_enabled: Optional[bool] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        privilege_model_version: Optional[str] = None,
        storage_root_credential_id: Optional[str] = None,
    ) -> MetastoreInfo:
        """Updates information for a specific metastore. The caller must be a metastore admin. If the **owner**
        field is set to the empty string (**""**), the ownership is updated to the System User.

        :param id: str
          Unique ID of the metastore.
        :param delta_sharing_organization_name: str (optional)
          The organization name of a Delta Sharing entity, to be used in Databricks-to-Databricks Delta
          Sharing as the official name.
        :param delta_sharing_recipient_token_lifetime_in_seconds: int (optional)
          The lifetime of delta sharing recipient token in seconds.
        :param delta_sharing_scope: :class:`DeltaSharingScopeEnum` (optional)
          The scope of Delta Sharing enabled for the metastore.
        :param external_access_enabled: bool (optional)
          Whether to allow non-DBR clients to directly access entities under the metastore.
        :param new_name: str (optional)
          New name for the metastore.
        :param owner: str (optional)
          The owner of the metastore.
        :param privilege_model_version: str (optional)
          Privilege model version of the metastore, of the form ``major.minor`` (e.g., ``1.0``).
        :param storage_root_credential_id: str (optional)
          UUID of storage credential to access the metastore storage_root.

        :returns: :class:`MetastoreInfo`
        """

        body = {}
        if delta_sharing_organization_name is not None:
            body["delta_sharing_organization_name"] = delta_sharing_organization_name
        if delta_sharing_recipient_token_lifetime_in_seconds is not None:
            body["delta_sharing_recipient_token_lifetime_in_seconds"] = (
                delta_sharing_recipient_token_lifetime_in_seconds
            )
        if delta_sharing_scope is not None:
            body["delta_sharing_scope"] = delta_sharing_scope.value
        if external_access_enabled is not None:
            body["external_access_enabled"] = external_access_enabled
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if privilege_model_version is not None:
            body["privilege_model_version"] = privilege_model_version
        if storage_root_credential_id is not None:
            body["storage_root_credential_id"] = storage_root_credential_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/metastores/{id}", body=body, headers=headers)
        return MetastoreInfo.from_dict(res)

    def update_assignment(
        self, workspace_id: int, *, default_catalog_name: Optional[str] = None, metastore_id: Optional[str] = None
    ):
        """Updates a metastore assignment. This operation can be used to update **metastore_id** or
        **default_catalog_name** for a specified Workspace, if the Workspace is already assigned a metastore.
        The caller must be an account admin to update **metastore_id**; otherwise, the caller can be a
        Workspace admin.

        :param workspace_id: int
          A workspace ID.
        :param default_catalog_name: str (optional)
          The name of the default catalog in the metastore. This field is deprecated. Please use "Default
          Namespace API" to configure the default catalog for a Databricks workspace.
        :param metastore_id: str (optional)
          The unique ID of the metastore.


        """

        body = {}
        if default_catalog_name is not None:
            body["default_catalog_name"] = default_catalog_name
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PATCH", f"/api/2.1/unity-catalog/workspaces/{workspace_id}/metastore", body=body, headers=headers)


class ModelVersionsAPI:
    """Databricks provides a hosted version of MLflow Model Registry in Unity Catalog. Models in Unity Catalog
    provide centralized access control, auditing, lineage, and discovery of ML models across Databricks
    workspaces.

    This API reference documents the REST endpoints for managing model versions in Unity Catalog. For more
    details, see the [registered models API docs](/api/workspace/registeredmodels)."""

    def __init__(self, api_client):
        self._api = api_client

    def delete(self, full_name: str, version: int):
        """Deletes a model version from the specified registered model. Any aliases assigned to the model version
        will also be deleted.

        The caller must be a metastore admin or an owner of the parent registered model. For the latter case,
        the caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the parent registered model, in the form
          ``catalog_name.schema_name.model_name``.
        :param version: int
          The integer version number of the model version


        """

        headers = {}

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/models/{full_name}/versions/{version}", headers=headers)

    def get(
        self,
        full_name: str,
        version: int,
        *,
        include_aliases: Optional[bool] = None,
        include_browse: Optional[bool] = None,
    ) -> ModelVersionInfo:
        """Get a model version.

        The caller must be a metastore admin or an owner of (or have the **EXECUTE** privilege on) the parent
        registered model. For the latter case, the caller must also be the owner or have the **USE_CATALOG**
        privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the parent registered model, in the form
          ``catalog_name.schema_name.model_name``.
        :param version: int
          The integer version number of the model version
        :param include_aliases: bool (optional)
          Whether to include aliases associated with the model version in the response
        :param include_browse: bool (optional)
          Whether to include model versions in the response for which the principal can only access selective
          metadata for

        :returns: :class:`ModelVersionInfo`
        """

        query = {}
        if include_aliases is not None:
            query["include_aliases"] = include_aliases
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.1/unity-catalog/models/{full_name}/versions/{version}", query=query, headers=headers
        )
        return ModelVersionInfo.from_dict(res)

    def get_by_alias(self, full_name: str, alias: str, *, include_aliases: Optional[bool] = None) -> ModelVersionInfo:
        """Get a model version by alias.

        The caller must be a metastore admin or an owner of (or have the **EXECUTE** privilege on) the
        registered model. For the latter case, the caller must also be the owner or have the **USE_CATALOG**
        privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param alias: str
          The name of the alias
        :param include_aliases: bool (optional)
          Whether to include aliases associated with the model version in the response

        :returns: :class:`ModelVersionInfo`
        """

        query = {}
        if include_aliases is not None:
            query["include_aliases"] = include_aliases
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.1/unity-catalog/models/{full_name}/aliases/{alias}", query=query, headers=headers
        )
        return ModelVersionInfo.from_dict(res)

    def list(
        self,
        full_name: str,
        *,
        include_browse: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[ModelVersionInfo]:
        """List the model versions of the specified registered model, identified by its full three-level name
        (catalog.schema.model).

        The returned models are filtered based on the privileges of the calling user. For example, the
        metastore admin is able to list all the model versions. A regular user needs to be the owner or have
        the **EXECUTE** privilege on the parent registered model to receive the model versions in the
        response. For the latter case, the caller must also be the owner or have the **USE_CATALOG** privilege
        on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        There is no guarantee of a specific ordering of the elements in the response. The elements in the
        response will not contain any aliases or tags.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param full_name: str
          The full three-level name of the registered model under which to list model versions
        :param include_browse: bool (optional)
          Whether to include model versions in the response for which the principal can only access selective
          metadata for
        :param max_results: int (optional)
          Maximum number of model versions to return. If not set, the page length is set to a server
          configured value (100, as of 1/3/2024).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value(1000, as of 1/3/2024);
          - when set to 0, the page length is set to a server configured value (100, as of 1/3/2024)
            (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`ModelVersionInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET", f"/api/2.1/unity-catalog/models/{full_name}/versions", query=query, headers=headers
            )
            if "model_versions" in json:
                for v in json["model_versions"]:
                    yield ModelVersionInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        full_name: str,
        version: int,
        *,
        aliases: Optional[List[RegisteredModelAlias]] = None,
        catalog_name: Optional[str] = None,
        comment: Optional[str] = None,
        created_at: Optional[int] = None,
        created_by: Optional[str] = None,
        id: Optional[str] = None,
        metastore_id: Optional[str] = None,
        model_name: Optional[str] = None,
        model_version_dependencies: Optional[DependencyList] = None,
        run_id: Optional[str] = None,
        run_workspace_id: Optional[int] = None,
        schema_name: Optional[str] = None,
        source: Optional[str] = None,
        status: Optional[ModelVersionInfoStatus] = None,
        storage_location: Optional[str] = None,
        updated_at: Optional[int] = None,
        updated_by: Optional[str] = None,
    ) -> ModelVersionInfo:
        """Updates the specified model version.

        The caller must be a metastore admin or an owner of the parent registered model. For the latter case,
        the caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        Currently only the comment of the model version can be updated.

        :param full_name: str
          The three-level (fully qualified) name of the parent registered model, in the form
          ``catalog_name.schema_name.model_name``.
        :param version: int
          The integer version number of the model version
        :param aliases: List[:class:`RegisteredModelAlias`] (optional)
          List of aliases associated with the model version
        :param catalog_name: str (optional)
          The name of the catalog containing the model version
        :param comment: str (optional)
          The comment attached to the model version
        :param created_at: int (optional)
          Time at which the model version was created, in epoch milliseconds.
        :param created_by: str (optional)
          The identifier of the user who created the model version
        :param id: str (optional)
          The unique identifier of the model version
        :param metastore_id: str (optional)
          The unique identifier of the metastore containing the model version
        :param model_name: str (optional)
          The name of the parent registered model of the model version, relative to parent schema
        :param model_version_dependencies: :class:`DependencyList` (optional)
          Model version dependencies, for feature-store packaged models
        :param run_id: str (optional)
          MLflow run ID used when creating the model version, if ``source`` was generated by an experiment run
          stored in an MLflow tracking server
        :param run_workspace_id: int (optional)
          ID of the Databricks workspace containing the MLflow run that generated this model version, if
          applicable
        :param schema_name: str (optional)
          The name of the schema containing the model version, relative to parent catalog
        :param source: str (optional)
          URI indicating the location of the source artifacts (files) for the model version
        :param status: :class:`ModelVersionInfoStatus` (optional)
          Current status of the model version. Newly created model versions start in PENDING_REGISTRATION
          status, then move to READY status once the model version files are uploaded and the model version is
          finalized. Only model versions in READY status can be loaded for inference or served.
        :param storage_location: str (optional)
          The storage location on the cloud under which model version data files are stored
        :param updated_at: int (optional)
          Time at which the model version was last updated, in epoch milliseconds.
        :param updated_by: str (optional)
          The identifier of the user who updated the model version last time

        :returns: :class:`ModelVersionInfo`
        """

        body = {}
        if aliases is not None:
            body["aliases"] = [v.as_dict() for v in aliases]
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if comment is not None:
            body["comment"] = comment
        if created_at is not None:
            body["created_at"] = created_at
        if created_by is not None:
            body["created_by"] = created_by
        if id is not None:
            body["id"] = id
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        if model_name is not None:
            body["model_name"] = model_name
        if model_version_dependencies is not None:
            body["model_version_dependencies"] = model_version_dependencies.as_dict()
        if run_id is not None:
            body["run_id"] = run_id
        if run_workspace_id is not None:
            body["run_workspace_id"] = run_workspace_id
        if schema_name is not None:
            body["schema_name"] = schema_name
        if source is not None:
            body["source"] = source
        if status is not None:
            body["status"] = status.value
        if storage_location is not None:
            body["storage_location"] = storage_location
        if updated_at is not None:
            body["updated_at"] = updated_at
        if updated_by is not None:
            body["updated_by"] = updated_by
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.1/unity-catalog/models/{full_name}/versions/{version}", body=body, headers=headers
        )
        return ModelVersionInfo.from_dict(res)


class OnlineTablesAPI:
    """Online tables provide lower latency and higher QPS access to data from Delta tables."""

    def __init__(self, api_client):
        self._api = api_client

    def wait_get_online_table_active(
        self, name: str, timeout=timedelta(minutes=20), callback: Optional[Callable[[OnlineTable], None]] = None
    ) -> OnlineTable:
        deadline = time.time() + timeout.total_seconds()
        target_states = (ProvisioningInfoState.ACTIVE,)
        failure_states = (ProvisioningInfoState.FAILED,)
        status_message = "polling..."
        attempt = 1
        while time.time() < deadline:
            poll = self.get(name=name)
            status = poll.unity_catalog_provisioning_state
            status_message = f"current status: {status}"
            if status in target_states:
                return poll
            if callback:
                callback(poll)
            if status in failure_states:
                msg = f"failed to reach ACTIVE, got {status}: {status_message}"
                raise OperationFailed(msg)
            prefix = f"name={name}"
            sleep = attempt
            if sleep > 10:
                # sleep 10s max per attempt
                sleep = 10
            _LOG.debug(f"{prefix}: ({status}) {status_message} (sleeping ~{sleep}s)")
            time.sleep(sleep + random.random())
            attempt += 1
        raise TimeoutError(f"timed out after {timeout}: {status_message}")

    def create(self, table: OnlineTable) -> Wait[OnlineTable]:
        """Create a new Online Table.

        :param table: :class:`OnlineTable`
          Specification of the online table to be created.

        :returns:
          Long-running operation waiter for :class:`OnlineTable`.
          See :method:wait_get_online_table_active for more details.
        """

        body = table.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        op_response = self._api.do("POST", "/api/2.0/online-tables", body=body, headers=headers)
        return Wait(
            self.wait_get_online_table_active, response=OnlineTable.from_dict(op_response), name=op_response["name"]
        )

    def create_and_wait(self, table: OnlineTable, timeout=timedelta(minutes=20)) -> OnlineTable:
        return self.create(table=table).result(timeout=timeout)

    def delete(self, name: str):
        """Delete an online table. Warning: This will delete all the data in the online table. If the source
        Delta table was deleted or modified since this Online Table was created, this will lose the data
        forever!

        :param name: str
          Full three-part (catalog, schema, table) name of the table.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.0/online-tables/{name}", headers=headers)

    def get(self, name: str) -> OnlineTable:
        """Get information about an existing online table and its status.

        :param name: str
          Full three-part (catalog, schema, table) name of the table.

        :returns: :class:`OnlineTable`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/online-tables/{name}", headers=headers)
        return OnlineTable.from_dict(res)


class PoliciesAPI:
    """Attribute-Based Access Control (ABAC) provides high leverage governance for enforcing compliance policies
    in Unity Catalog. With ABAC policies, access is controlled in a hierarchical and scalable manner, based on
    data attributes rather than specific resources, enabling more flexible and comprehensive access control.
    ABAC policies in Unity Catalog support conditions on securable properties, governance tags, and
    environment contexts. Callers must have the ``MANAGE`` privilege on a securable to view, create, update,
    or delete ABAC policies."""

    def __init__(self, api_client):
        self._api = api_client

    def create_policy(self, policy_info: PolicyInfo) -> PolicyInfo:
        """Creates a new policy on a securable. The new policy applies to the securable and all its descendants.

        :param policy_info: :class:`PolicyInfo`
          Required. The policy to create.

        :returns: :class:`PolicyInfo`
        """

        body = policy_info.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/policies", body=body, headers=headers)
        return PolicyInfo.from_dict(res)

    def delete_policy(self, on_securable_type: str, on_securable_fullname: str, name: str) -> DeletePolicyResponse:
        """Delete an ABAC policy defined on a securable.

        :param on_securable_type: str
          Required. The type of the securable to delete the policy from.
        :param on_securable_fullname: str
          Required. The fully qualified name of the securable to delete the policy from.
        :param name: str
          Required. The name of the policy to delete

        :returns: :class:`DeletePolicyResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "DELETE",
            f"/api/2.1/unity-catalog/policies/{on_securable_type}/{on_securable_fullname}/{name}",
            headers=headers,
        )
        return DeletePolicyResponse.from_dict(res)

    def get_policy(self, on_securable_type: str, on_securable_fullname: str, name: str) -> PolicyInfo:
        """Get the policy definition on a securable

        :param on_securable_type: str
          Required. The type of the securable to retrieve the policy for.
        :param on_securable_fullname: str
          Required. The fully qualified name of securable to retrieve policy for.
        :param name: str
          Required. The name of the policy to retrieve.

        :returns: :class:`PolicyInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.1/unity-catalog/policies/{on_securable_type}/{on_securable_fullname}/{name}",
            headers=headers,
        )
        return PolicyInfo.from_dict(res)

    def list_policies(
        self,
        on_securable_type: str,
        on_securable_fullname: str,
        *,
        include_inherited: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[PolicyInfo]:
        """List all policies defined on a securable. Optionally, the list can include inherited policies defined
        on the securable's parent schema or catalog.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param on_securable_type: str
          Required. The type of the securable to list policies for.
        :param on_securable_fullname: str
          Required. The fully qualified name of securable to list policies for.
        :param include_inherited: bool (optional)
          Optional. Whether to include policies defined on parent securables. By default, the inherited
          policies are not included.
        :param max_results: int (optional)
          Optional. Maximum number of policies to return on a single page (page length).

          - When not set or set to 0, the page length is set to a server configured value (recommended);
          - When set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
        :param page_token: str (optional)
          Optional. Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`PolicyInfo`
        """

        query = {}
        if include_inherited is not None:
            query["include_inherited"] = include_inherited
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/unity-catalog/policies/{on_securable_type}/{on_securable_fullname}",
                query=query,
                headers=headers,
            )
            if "policies" in json:
                for v in json["policies"]:
                    yield PolicyInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_policy(
        self,
        on_securable_type: str,
        on_securable_fullname: str,
        name: str,
        policy_info: PolicyInfo,
        *,
        update_mask: Optional[str] = None,
    ) -> PolicyInfo:
        """Update an ABAC policy on a securable.

        :param on_securable_type: str
          Required. The type of the securable to update the policy for.
        :param on_securable_fullname: str
          Required. The fully qualified name of the securable to update the policy for.
        :param name: str
          Required. The name of the policy to update.
        :param policy_info: :class:`PolicyInfo`
          Optional fields to update. This is the request body for updating a policy. Use ``update_mask`` field
          to specify which fields in the request is to be updated.

          - If ``update_mask`` is empty or "*", all specified fields will be updated.
          - If ``update_mask`` is specified, only the fields specified in the ``update_mask`` will be updated.
            If a field is specified in ``update_mask`` and not set in the request, the field will be cleared.
            Users can use the update mask to explicitly unset optional fields such as ``exception_principals``
            and ``when_condition``.
        :param update_mask: str (optional)
          Optional. The update mask field for specifying user intentions on which fields to update in the
          request.

        :returns: :class:`PolicyInfo`
        """

        body = policy_info.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH",
            f"/api/2.1/unity-catalog/policies/{on_securable_type}/{on_securable_fullname}/{name}",
            query=query,
            body=body,
            headers=headers,
        )
        return PolicyInfo.from_dict(res)


class QualityMonitorsAPI:
    """Deprecated: Please use the Data Quality Monitors API instead (REST: /api/data-quality/v1/monitors), which
    manages both Data Profiling and Anomaly Detection.

    A monitor computes and monitors data or model quality metrics for a table over time. It generates metrics
    tables and a dashboard that you can use to monitor table health and set alerts. Most write operations
    require the user to be the owner of the table (or its parent schema or parent catalog). Viewing the
    dashboard, computed metrics, or monitor configuration only requires the user to have **SELECT** privileges
    on the table (along with **USE_SCHEMA** and **USE_CATALOG**)."""

    def __init__(self, api_client):
        self._api = api_client

    def cancel_refresh(self, table_name: str, refresh_id: int):
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Cancels an
        already-initiated refresh job.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. table_name is case insensitive and spaces are
          disallowed.
        :param refresh_id: int


        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "POST",
            f"/api/2.1/unity-catalog/tables/{table_name}/monitor/refreshes/{refresh_id}/cancel",
            body=body,
            headers=headers,
        )

    def create(
        self,
        table_name: str,
        output_schema_name: str,
        assets_dir: str,
        *,
        baseline_table_name: Optional[str] = None,
        custom_metrics: Optional[List[MonitorMetric]] = None,
        data_classification_config: Optional[MonitorDataClassificationConfig] = None,
        inference_log: Optional[MonitorInferenceLog] = None,
        latest_monitor_failure_msg: Optional[str] = None,
        notifications: Optional[MonitorNotifications] = None,
        schedule: Optional[MonitorCronSchedule] = None,
        skip_builtin_dashboard: Optional[bool] = None,
        slicing_exprs: Optional[List[str]] = None,
        snapshot: Optional[MonitorSnapshot] = None,
        time_series: Optional[MonitorTimeSeries] = None,
        warehouse_id: Optional[str] = None,
    ) -> MonitorInfo:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Creates a new
        monitor for the specified table.

        The caller must either:

        1. be an owner of the table's parent catalog, have **USE_SCHEMA** on the table's parent schema, and
           have **SELECT** access on the table
        2. have **USE_CATALOG** on the table's parent catalog, be an owner of the table's parent schema, and
           have **SELECT** access on the table.
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - be an owner of the table.

        Workspace assets, such as the dashboard, will be created in the workspace where this call was made.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. This field corresponds to the
          {full_table_name_arg} arg in the endpoint path.
        :param output_schema_name: str
          [Create:REQ Update:REQ] Schema where output tables are created. Needs to be in 2-level format
          {catalog}.{schema}
        :param assets_dir: str
          [Create:REQ Update:IGN] Field for specifying the absolute path to a custom directory to store
          data-monitoring assets. Normally prepopulated to a default user location via UI and Python APIs.
        :param baseline_table_name: str (optional)
          [Create:OPT Update:OPT] Baseline table name. Baseline data is used to compute drift from the data in
          the monitored ``table_name``. The baseline table and the monitored table shall have the same schema.
        :param custom_metrics: List[:class:`MonitorMetric`] (optional)
          [Create:OPT Update:OPT] Custom metrics.
        :param data_classification_config: :class:`MonitorDataClassificationConfig` (optional)
          [Create:OPT Update:OPT] Data classification related config.
        :param inference_log: :class:`MonitorInferenceLog` (optional)
        :param latest_monitor_failure_msg: str (optional)
          [Create:ERR Update:IGN] The latest error message for a monitor failure.
        :param notifications: :class:`MonitorNotifications` (optional)
          [Create:OPT Update:OPT] Field for specifying notification settings.
        :param schedule: :class:`MonitorCronSchedule` (optional)
          [Create:OPT Update:OPT] The monitor schedule.
        :param skip_builtin_dashboard: bool (optional)
          Whether to skip creating a default dashboard summarizing data quality metrics.
        :param slicing_exprs: List[str] (optional)
          [Create:OPT Update:OPT] List of column expressions to slice data with for targeted analysis. The
          data is grouped by each expression independently, resulting in a separate slice for each predicate
          and its complements. For example ``slicing_exprs=[“col_1”, “col_2 > 10”]`` will generate the
          following slices: two slices for ``col_2 > 10`` (True and False), and one slice per unique value in
          ``col1``. For high-cardinality columns, only the top 100 unique values by frequency will generate
          slices.
        :param snapshot: :class:`MonitorSnapshot` (optional)
          Configuration for monitoring snapshot tables.
        :param time_series: :class:`MonitorTimeSeries` (optional)
          Configuration for monitoring time series tables.
        :param warehouse_id: str (optional)
          Optional argument to specify the warehouse for dashboard creation. If not specified, the first
          running warehouse will be used.

        :returns: :class:`MonitorInfo`
        """

        body = {}
        if assets_dir is not None:
            body["assets_dir"] = assets_dir
        if baseline_table_name is not None:
            body["baseline_table_name"] = baseline_table_name
        if custom_metrics is not None:
            body["custom_metrics"] = [v.as_dict() for v in custom_metrics]
        if data_classification_config is not None:
            body["data_classification_config"] = data_classification_config.as_dict()
        if inference_log is not None:
            body["inference_log"] = inference_log.as_dict()
        if latest_monitor_failure_msg is not None:
            body["latest_monitor_failure_msg"] = latest_monitor_failure_msg
        if notifications is not None:
            body["notifications"] = notifications.as_dict()
        if output_schema_name is not None:
            body["output_schema_name"] = output_schema_name
        if schedule is not None:
            body["schedule"] = schedule.as_dict()
        if skip_builtin_dashboard is not None:
            body["skip_builtin_dashboard"] = skip_builtin_dashboard
        if slicing_exprs is not None:
            body["slicing_exprs"] = [v for v in slicing_exprs]
        if snapshot is not None:
            body["snapshot"] = snapshot.as_dict()
        if time_series is not None:
            body["time_series"] = time_series.as_dict()
        if warehouse_id is not None:
            body["warehouse_id"] = warehouse_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.1/unity-catalog/tables/{table_name}/monitor", body=body, headers=headers)
        return MonitorInfo.from_dict(res)

    def delete(self, table_name: str) -> DeleteMonitorResponse:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Deletes a monitor
        for the specified table.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - be an owner of the table.

        Additionally, the call must be made from the workspace where the monitor was created.

        Note that the metric tables and dashboard will not be deleted as part of this call; those assets must
        be manually cleaned up (if desired).

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. This field corresponds to the
          {full_table_name_arg} arg in the endpoint path.

        :returns: :class:`DeleteMonitorResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("DELETE", f"/api/2.1/unity-catalog/tables/{table_name}/monitor", headers=headers)
        return DeleteMonitorResponse.from_dict(res)

    def get(self, table_name: str) -> MonitorInfo:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Gets a monitor for
        the specified table.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema.
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - **SELECT** privilege on the table.

        The returned information includes configuration values, as well as information on assets created by
        the monitor. Some information (e.g., dashboard) may be filtered out if the caller is in a different
        workspace than where the monitor was created.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. This field corresponds to the
          {full_table_name_arg} arg in the endpoint path.

        :returns: :class:`MonitorInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/tables/{table_name}/monitor", headers=headers)
        return MonitorInfo.from_dict(res)

    def get_refresh(self, table_name: str, refresh_id: int) -> MonitorRefreshInfo:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Gets info about a
        specific monitor refresh using the given refresh ID.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - **SELECT** privilege on the table.

        Additionally, the call must be made from the workspace where the monitor was created.

        :param table_name: str
          Full name of the table.
        :param refresh_id: int
          ID of the refresh.

        :returns: :class:`MonitorRefreshInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET", f"/api/2.1/unity-catalog/tables/{table_name}/monitor/refreshes/{refresh_id}", headers=headers
        )
        return MonitorRefreshInfo.from_dict(res)

    def list_refreshes(self, table_name: str) -> MonitorRefreshListResponse:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Gets an array
        containing the history of the most recent refreshes (up to 25) for this table.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - **SELECT** privilege on the table.

        Additionally, the call must be made from the workspace where the monitor was created.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. table_name is case insensitive and spaces are
          disallowed.

        :returns: :class:`MonitorRefreshListResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/tables/{table_name}/monitor/refreshes", headers=headers)
        return MonitorRefreshListResponse.from_dict(res)

    def regenerate_dashboard(
        self, table_name: str, *, warehouse_id: Optional[str] = None
    ) -> RegenerateDashboardResponse:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Regenerates the
        monitoring dashboard for the specified table.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - be an owner of the table

        The call must be made from the workspace where the monitor was created. The dashboard will be
        regenerated in the assets directory that was specified when the monitor was created.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. This field corresponds to the
          {full_table_name_arg} arg in the endpoint path.
        :param warehouse_id: str (optional)
          Optional argument to specify the warehouse for dashboard regeneration. If not specified, the first
          running warehouse will be used.

        :returns: :class:`RegenerateDashboardResponse`
        """

        body = {}
        if warehouse_id is not None:
            body["warehouse_id"] = warehouse_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", f"/api/2.1/quality-monitoring/tables/{table_name}/monitor/dashboard", body=body, headers=headers
        )
        return RegenerateDashboardResponse.from_dict(res)

    def run_refresh(self, table_name: str) -> MonitorRefreshInfo:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Queues a metric
        refresh on the monitor for the specified table. The refresh will execute in the background.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - be an owner of the table

        Additionally, the call must be made from the workspace where the monitor was created.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. table_name is case insensitive and spaces are
          disallowed.

        :returns: :class:`MonitorRefreshInfo`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "POST", f"/api/2.1/unity-catalog/tables/{table_name}/monitor/refreshes", body=body, headers=headers
        )
        return MonitorRefreshInfo.from_dict(res)

    def update(
        self,
        table_name: str,
        output_schema_name: str,
        *,
        baseline_table_name: Optional[str] = None,
        custom_metrics: Optional[List[MonitorMetric]] = None,
        dashboard_id: Optional[str] = None,
        data_classification_config: Optional[MonitorDataClassificationConfig] = None,
        inference_log: Optional[MonitorInferenceLog] = None,
        latest_monitor_failure_msg: Optional[str] = None,
        notifications: Optional[MonitorNotifications] = None,
        schedule: Optional[MonitorCronSchedule] = None,
        slicing_exprs: Optional[List[str]] = None,
        snapshot: Optional[MonitorSnapshot] = None,
        time_series: Optional[MonitorTimeSeries] = None,
    ) -> MonitorInfo:
        """Deprecated: Use Data Quality Monitors API instead (/api/data-quality/v1/monitors). Updates a monitor
        for the specified table.

        The caller must either:

        1. be an owner of the table's parent catalog
        2. have **USE_CATALOG** on the table's parent catalog and be an owner of the table's parent schema
        3. have the following permissions:

        - **USE_CATALOG** on the table's parent catalog
        - **USE_SCHEMA** on the table's parent schema
        - be an owner of the table.

        Additionally, the call must be made from the workspace where the monitor was created, and the caller
        must be the original creator of the monitor.

        Certain configuration fields, such as output asset identifiers, cannot be updated.

        :param table_name: str
          UC table name in format ``catalog.schema.table_name``. This field corresponds to the
          {full_table_name_arg} arg in the endpoint path.
        :param output_schema_name: str
          [Create:REQ Update:REQ] Schema where output tables are created. Needs to be in 2-level format
          {catalog}.{schema}
        :param baseline_table_name: str (optional)
          [Create:OPT Update:OPT] Baseline table name. Baseline data is used to compute drift from the data in
          the monitored ``table_name``. The baseline table and the monitored table shall have the same schema.
        :param custom_metrics: List[:class:`MonitorMetric`] (optional)
          [Create:OPT Update:OPT] Custom metrics.
        :param dashboard_id: str (optional)
          [Create:ERR Update:OPT] Id of dashboard that visualizes the computed metrics. This can be empty if
          the monitor is in PENDING state.
        :param data_classification_config: :class:`MonitorDataClassificationConfig` (optional)
          [Create:OPT Update:OPT] Data classification related config.
        :param inference_log: :class:`MonitorInferenceLog` (optional)
        :param latest_monitor_failure_msg: str (optional)
          [Create:ERR Update:IGN] The latest error message for a monitor failure.
        :param notifications: :class:`MonitorNotifications` (optional)
          [Create:OPT Update:OPT] Field for specifying notification settings.
        :param schedule: :class:`MonitorCronSchedule` (optional)
          [Create:OPT Update:OPT] The monitor schedule.
        :param slicing_exprs: List[str] (optional)
          [Create:OPT Update:OPT] List of column expressions to slice data with for targeted analysis. The
          data is grouped by each expression independently, resulting in a separate slice for each predicate
          and its complements. For example ``slicing_exprs=[“col_1”, “col_2 > 10”]`` will generate the
          following slices: two slices for ``col_2 > 10`` (True and False), and one slice per unique value in
          ``col1``. For high-cardinality columns, only the top 100 unique values by frequency will generate
          slices.
        :param snapshot: :class:`MonitorSnapshot` (optional)
          Configuration for monitoring snapshot tables.
        :param time_series: :class:`MonitorTimeSeries` (optional)
          Configuration for monitoring time series tables.

        :returns: :class:`MonitorInfo`
        """

        body = {}
        if baseline_table_name is not None:
            body["baseline_table_name"] = baseline_table_name
        if custom_metrics is not None:
            body["custom_metrics"] = [v.as_dict() for v in custom_metrics]
        if dashboard_id is not None:
            body["dashboard_id"] = dashboard_id
        if data_classification_config is not None:
            body["data_classification_config"] = data_classification_config.as_dict()
        if inference_log is not None:
            body["inference_log"] = inference_log.as_dict()
        if latest_monitor_failure_msg is not None:
            body["latest_monitor_failure_msg"] = latest_monitor_failure_msg
        if notifications is not None:
            body["notifications"] = notifications.as_dict()
        if output_schema_name is not None:
            body["output_schema_name"] = output_schema_name
        if schedule is not None:
            body["schedule"] = schedule.as_dict()
        if slicing_exprs is not None:
            body["slicing_exprs"] = [v for v in slicing_exprs]
        if snapshot is not None:
            body["snapshot"] = snapshot.as_dict()
        if time_series is not None:
            body["time_series"] = time_series.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PUT", f"/api/2.1/unity-catalog/tables/{table_name}/monitor", body=body, headers=headers)
        return MonitorInfo.from_dict(res)


class RegisteredModelsAPI:
    """Databricks provides a hosted version of MLflow Model Registry in Unity Catalog. Models in Unity Catalog
    provide centralized access control, auditing, lineage, and discovery of ML models across Databricks
    workspaces.

    An MLflow registered model resides in the third layer of Unity Catalog’s three-level namespace.
    Registered models contain model versions, which correspond to actual ML models (MLflow models). Creating
    new model versions requires use of the MLflow Python client. After model versions are created, you can
    load them for batch inference using MLflow Python client APIs, or deploy them for real-time serving using
    Databricks Model Serving.

    All operations on registered models and model versions require USE_CATALOG permissions on the enclosing
    catalog and USE_SCHEMA permissions on the enclosing schema. In addition, the following additional
    privileges are required for various operations:

    - To create a registered model, users must additionally have the CREATE_MODEL permission on the target
      schema.
    - To view registered model or model version metadata, model version data files, or invoke a model version,
      users must additionally have the EXECUTE permission on the registered model
    - To update registered model or model version tags, users must additionally have APPLY TAG permissions on
      the registered model
    - To update other registered model or model version metadata (comments, aliases) create a new model
      version, or update permissions on the registered model, users must be owners of the registered model.

    Note: The securable type for models is FUNCTION. When using REST APIs (for example, tagging, grants) that
    specify a securable type, use FUNCTION as the securable type."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        *,
        aliases: Optional[List[RegisteredModelAlias]] = None,
        browse_only: Optional[bool] = None,
        catalog_name: Optional[str] = None,
        comment: Optional[str] = None,
        created_at: Optional[int] = None,
        created_by: Optional[str] = None,
        full_name: Optional[str] = None,
        metastore_id: Optional[str] = None,
        name: Optional[str] = None,
        owner: Optional[str] = None,
        schema_name: Optional[str] = None,
        storage_location: Optional[str] = None,
        updated_at: Optional[int] = None,
        updated_by: Optional[str] = None,
    ) -> RegisteredModelInfo:
        """Creates a new registered model in Unity Catalog.

        File storage for model versions in the registered model will be located in the default location which
        is specified by the parent schema, or the parent catalog, or the Metastore.

        For registered model creation to succeed, the user must satisfy the following conditions:

        - The caller must be a metastore admin, or be the owner of the parent catalog and schema, or have the
          **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent
          schema.
        - The caller must have the **CREATE MODEL** or **CREATE FUNCTION** privilege on the parent schema.

        :param aliases: List[:class:`RegisteredModelAlias`] (optional)
          List of aliases associated with the registered model
        :param browse_only: bool (optional)
          Indicates whether the principal is limited to retrieving metadata for the associated object through
          the BROWSE privilege when include_browse is enabled in the request.
        :param catalog_name: str (optional)
          The name of the catalog where the schema and the registered model reside
        :param comment: str (optional)
          The comment attached to the registered model
        :param created_at: int (optional)
          Creation timestamp of the registered model in milliseconds since the Unix epoch
        :param created_by: str (optional)
          The identifier of the user who created the registered model
        :param full_name: str (optional)
          The three-level (fully qualified) name of the registered model
        :param metastore_id: str (optional)
          The unique identifier of the metastore
        :param name: str (optional)
          The name of the registered model
        :param owner: str (optional)
          The identifier of the user who owns the registered model
        :param schema_name: str (optional)
          The name of the schema where the registered model resides
        :param storage_location: str (optional)
          The storage location on the cloud under which model version data files are stored
        :param updated_at: int (optional)
          Last-update timestamp of the registered model in milliseconds since the Unix epoch
        :param updated_by: str (optional)
          The identifier of the user who updated the registered model last time

        :returns: :class:`RegisteredModelInfo`
        """

        body = {}
        if aliases is not None:
            body["aliases"] = [v.as_dict() for v in aliases]
        if browse_only is not None:
            body["browse_only"] = browse_only
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if comment is not None:
            body["comment"] = comment
        if created_at is not None:
            body["created_at"] = created_at
        if created_by is not None:
            body["created_by"] = created_by
        if full_name is not None:
            body["full_name"] = full_name
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        if name is not None:
            body["name"] = name
        if owner is not None:
            body["owner"] = owner
        if schema_name is not None:
            body["schema_name"] = schema_name
        if storage_location is not None:
            body["storage_location"] = storage_location
        if updated_at is not None:
            body["updated_at"] = updated_at
        if updated_by is not None:
            body["updated_by"] = updated_by
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/models", body=body, headers=headers)
        return RegisteredModelInfo.from_dict(res)

    def delete(self, full_name: str):
        """Deletes a registered model and all its model versions from the specified parent catalog and schema.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model


        """

        headers = {}

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/models/{full_name}", headers=headers)

    def delete_alias(self, full_name: str, alias: str):
        """Deletes a registered model alias.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param alias: str
          The name of the alias


        """

        headers = {}

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/models/{full_name}/aliases/{alias}", headers=headers)

    def get(
        self, full_name: str, *, include_aliases: Optional[bool] = None, include_browse: Optional[bool] = None
    ) -> RegisteredModelInfo:
        """Get a registered model.

        The caller must be a metastore admin or an owner of (or have the **EXECUTE** privilege on) the
        registered model. For the latter case, the caller must also be the owner or have the **USE_CATALOG**
        privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param include_aliases: bool (optional)
          Whether to include registered model aliases in the response
        :param include_browse: bool (optional)
          Whether to include registered models in the response for which the principal can only access
          selective metadata for

        :returns: :class:`RegisteredModelInfo`
        """

        query = {}
        if include_aliases is not None:
            query["include_aliases"] = include_aliases
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/models/{full_name}", query=query, headers=headers)
        return RegisteredModelInfo.from_dict(res)

    def list(
        self,
        *,
        catalog_name: Optional[str] = None,
        include_browse: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        schema_name: Optional[str] = None,
    ) -> Iterator[RegisteredModelInfo]:
        """List registered models. You can list registered models under a particular schema, or list all
        registered models in the current metastore.

        The returned models are filtered based on the privileges of the calling user. For example, the
        metastore admin is able to list all the registered models. A regular user needs to be the owner or
        have the **EXECUTE** privilege on the registered model to receive the registered models in the
        response. For the latter case, the caller must also be the owner or have the **USE_CATALOG** privilege
        on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        There is no guarantee of a specific ordering of the elements in the response.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param catalog_name: str (optional)
          The identifier of the catalog under which to list registered models. If specified, schema_name must
          be specified.
        :param include_browse: bool (optional)
          Whether to include registered models in the response for which the principal can only access
          selective metadata for
        :param max_results: int (optional)
          Max number of registered models to return.

          If both catalog and schema are specified:

          - when max_results is not specified, the page length is set to a server configured value (10000, as
            of 4/2/2024).
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (10000, as of 4/2/2024);
          - when set to 0, the page length is set to a server configured value (10000, as of 4/2/2024);
          - when set to a value less than 0, an invalid parameter error is returned;

          If neither schema nor catalog is specified:

          - when max_results is not specified, the page length is set to a server configured value (100, as of
            4/2/2024).
          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (1000, as of 4/2/2024);
          - when set to 0, the page length is set to a server configured value (100, as of 4/2/2024);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque token to send for the next page of results (pagination).
        :param schema_name: str (optional)
          The identifier of the schema under which to list registered models. If specified, catalog_name must
          be specified.

        :returns: Iterator over :class:`RegisteredModelInfo`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_browse is not None:
            query["include_browse"] = include_browse
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/models", query=query, headers=headers)
            if "registered_models" in json:
                for v in json["registered_models"]:
                    yield RegisteredModelInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def set_alias(self, full_name: str, alias: str, version_num: int) -> RegisteredModelAlias:
        """Set an alias on the specified registered model.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param alias: str
          The name of the alias
        :param version_num: int
          The version number of the model version to which the alias points

        :returns: :class:`RegisteredModelAlias`
        """

        body = {}
        if version_num is not None:
            body["version_num"] = version_num
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PUT", f"/api/2.1/unity-catalog/models/{full_name}/aliases/{alias}", body=body, headers=headers
        )
        return RegisteredModelAlias.from_dict(res)

    def update(
        self,
        full_name: str,
        *,
        aliases: Optional[List[RegisteredModelAlias]] = None,
        browse_only: Optional[bool] = None,
        catalog_name: Optional[str] = None,
        comment: Optional[str] = None,
        created_at: Optional[int] = None,
        created_by: Optional[str] = None,
        metastore_id: Optional[str] = None,
        name: Optional[str] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        schema_name: Optional[str] = None,
        storage_location: Optional[str] = None,
        updated_at: Optional[int] = None,
        updated_by: Optional[str] = None,
    ) -> RegisteredModelInfo:
        """Updates the specified registered model.

        The caller must be a metastore admin or an owner of the registered model. For the latter case, the
        caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        Currently only the name, the owner or the comment of the registered model can be updated.

        :param full_name: str
          The three-level (fully qualified) name of the registered model
        :param aliases: List[:class:`RegisteredModelAlias`] (optional)
          List of aliases associated with the registered model
        :param browse_only: bool (optional)
          Indicates whether the principal is limited to retrieving metadata for the associated object through
          the BROWSE privilege when include_browse is enabled in the request.
        :param catalog_name: str (optional)
          The name of the catalog where the schema and the registered model reside
        :param comment: str (optional)
          The comment attached to the registered model
        :param created_at: int (optional)
          Creation timestamp of the registered model in milliseconds since the Unix epoch
        :param created_by: str (optional)
          The identifier of the user who created the registered model
        :param metastore_id: str (optional)
          The unique identifier of the metastore
        :param name: str (optional)
          The name of the registered model
        :param new_name: str (optional)
          New name for the registered model.
        :param owner: str (optional)
          The identifier of the user who owns the registered model
        :param schema_name: str (optional)
          The name of the schema where the registered model resides
        :param storage_location: str (optional)
          The storage location on the cloud under which model version data files are stored
        :param updated_at: int (optional)
          Last-update timestamp of the registered model in milliseconds since the Unix epoch
        :param updated_by: str (optional)
          The identifier of the user who updated the registered model last time

        :returns: :class:`RegisteredModelInfo`
        """

        body = {}
        if aliases is not None:
            body["aliases"] = [v.as_dict() for v in aliases]
        if browse_only is not None:
            body["browse_only"] = browse_only
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if comment is not None:
            body["comment"] = comment
        if created_at is not None:
            body["created_at"] = created_at
        if created_by is not None:
            body["created_by"] = created_by
        if metastore_id is not None:
            body["metastore_id"] = metastore_id
        if name is not None:
            body["name"] = name
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if schema_name is not None:
            body["schema_name"] = schema_name
        if storage_location is not None:
            body["storage_location"] = storage_location
        if updated_at is not None:
            body["updated_at"] = updated_at
        if updated_by is not None:
            body["updated_by"] = updated_by
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/models/{full_name}", body=body, headers=headers)
        return RegisteredModelInfo.from_dict(res)


class ResourceQuotasAPI:
    """Unity Catalog enforces resource quotas on all securable objects, which limits the number of resources that
    can be created. Quotas are expressed in terms of a resource type and a parent (for example, tables per
    metastore or schemas per catalog). The resource quota APIs enable you to monitor your current usage and
    limits. For more information on resource quotas see the `Unity Catalog documentation
    <https://docs.databricks.com/en/data-governance/unity-catalog/index.html#resource-quotas>`__."""

    def __init__(self, api_client):
        self._api = api_client

    def get_quota(self, parent_securable_type: str, parent_full_name: str, quota_name: str) -> GetQuotaResponse:
        """The GetQuota API returns usage information for a single resource quota, defined as a child-parent
        pair. This API also refreshes the quota count if it is out of date. Refreshes are triggered
        asynchronously. The updated count might not be returned in the first call.

        :param parent_securable_type: str
          Securable type of the quota parent.
        :param parent_full_name: str
          Full name of the parent resource. Provide the metastore ID if the parent is a metastore.
        :param quota_name: str
          Name of the quota. Follows the pattern of the quota type, with "-quota" added as a suffix.

        :returns: :class:`GetQuotaResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "GET",
            f"/api/2.1/unity-catalog/resource-quotas/{parent_securable_type}/{parent_full_name}/{quota_name}",
            headers=headers,
        )
        return GetQuotaResponse.from_dict(res)

    def list_quotas(
        self, *, max_results: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[QuotaInfo]:
        """ListQuotas returns all quota values under the metastore. There are no SLAs on the freshness of the
        counts returned. This API does not trigger a refresh of quota counts.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param max_results: int (optional)
          The number of quotas to return.
        :param page_token: str (optional)
          Opaque token for the next page of results.

        :returns: Iterator over :class:`QuotaInfo`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do(
                "GET", "/api/2.1/unity-catalog/resource-quotas/all-resource-quotas", query=query, headers=headers
            )
            if "quotas" in json:
                for v in json["quotas"]:
                    yield QuotaInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]


class RfaAPI:
    """Request for Access enables users to request access for Unity Catalog securables.

    These APIs provide a standardized way for securable owners (or users with MANAGE privileges) to manage
    access request destinations."""

    def __init__(self, api_client):
        self._api = api_client

    def batch_create_access_requests(
        self, *, requests: Optional[List[CreateAccessRequest]] = None
    ) -> BatchCreateAccessRequestsResponse:
        """Creates access requests for Unity Catalog permissions for a specified principal on a securable object.
        This Batch API can take in multiple principals, securable objects, and permissions as the input and
        returns the access request destinations for each. Principals must be unique across the API call.

        The supported securable types are: "metastore", "catalog", "schema", "table", "external_location",
        "connection", "credential", "function", "registered_model", and "volume".

        :param requests: List[:class:`CreateAccessRequest`] (optional)
          A list of individual access requests, where each request corresponds to a set of permissions being
          requested on a list of securables for a specified principal.

          At most 30 requests per API call.

        :returns: :class:`BatchCreateAccessRequestsResponse`
        """

        body = {}
        if requests is not None:
            body["requests"] = [v.as_dict() for v in requests]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/3.0/rfa/requests", body=body, headers=headers)
        return BatchCreateAccessRequestsResponse.from_dict(res)

    def get_access_request_destinations(self, securable_type: str, full_name: str) -> AccessRequestDestinations:
        """Gets an array of access request destinations for the specified securable. Any caller can see URL
        destinations or the destinations on the metastore. Otherwise, only those with **BROWSE** permissions
        on the securable can see destinations.

        The supported securable types are: "metastore", "catalog", "schema", "table", "external_location",
        "connection", "credential", "function", "registered_model", and "volume".

        :param securable_type: str
          The type of the securable. Matching is case-insensitive, and hyphens may replace underscores in
          multi-word types.
        :param full_name: str
          The full name of the securable: the names of its parents followed by its own name, separated by
          dots, for example ``main.sales.orders`` for a table.

        :returns: :class:`AccessRequestDestinations`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/3.0/rfa/destinations/{securable_type}/{full_name}", headers=headers)
        return AccessRequestDestinations.from_dict(res)

    def update_access_request_destinations(
        self, access_request_destinations: AccessRequestDestinations, update_mask: str
    ) -> AccessRequestDestinations:
        """Updates the access request destinations for the given securable. The caller must be a metastore admin,
        the owner of the securable, or a user that has the **MANAGE** privilege on the securable in order to
        assign destinations. A maximum of 5 emails and 5 external notification destinations (Slack, Microsoft
        Teams, Generic Webhook, Databricks App Slack/Teams, Asana, ServiceNow, and EventBridge destinations)
        can be assigned to a securable. If a URL destination is assigned, no other destinations can be set. An
        update replaces every destination assigned directly to the securable in this workspace. An empty list
        removes them all.

        The supported securable types are: "metastore", "catalog", "schema", "table", "external_location",
        "connection", "credential", "function", "registered_model", and "volume".

        On a metastore that has a **url_configuration**, its URLs are shared by every workspace, while emails
        and webhooks are still saved per workspace. There, a URL destination replaces the configuration's
        **redirect_url** and clears its **dynamic_url**, so requests that used the **dynamic_url** go to the
        new URL. An update that has no URL destination and does not set **url_configuration** clears both
        URLs, in every workspace.

        :param access_request_destinations: :class:`AccessRequestDestinations`
          The access request destinations to assign to the securable. For each destination, a
          **destination_id** and **destination_type** must be defined.
        :param update_mask: str
          The paths of the field mask are not evaluated, because an update always replaces the full list of
          destinations.

        :returns: :class:`AccessRequestDestinations`
        """

        body = access_request_destinations.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", "/api/3.0/rfa/destinations", query=query, body=body, headers=headers)
        return AccessRequestDestinations.from_dict(res)


class SchemasAPI:
    """A schema (also called a database) is the second layer of Unity Catalog’s three-level namespace. A schema
    organizes tables, views, and functions. To access (or list) a table or view in a schema, users must have
    the USE_SCHEMA data permission on the schema and its parent catalog, and they must have the SELECT
    permission on the table or view."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        catalog_name: str,
        *,
        comment: Optional[str] = None,
        custom_max_retention_hours: Optional[int] = None,
        properties: Optional[Dict[str, str]] = None,
        storage_root: Optional[str] = None,
    ) -> SchemaInfo:
        """Creates a new schema for catalog in the Metastore. The caller must be a metastore admin, or have the
        **CREATE_SCHEMA** privilege in the parent catalog.

        :param name: str
          Name of schema, relative to parent catalog.
        :param catalog_name: str
          Name of parent catalog.
        :param comment: str (optional)
          User-provided free-form text description.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the schema remain recoverable for this number of hours before they are
          permanently purged. The value must be 0 or within the range allowed for the metastore. Schemas that
          do not set their own value inherit the parent catalog's value.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.
        :param storage_root: str (optional)
          Managed tables and volumes in the schema are stored under this storage root URL. The path must be
          inside an external location on which the caller has the CREATE MANAGED STORAGE privilege. If
          omitted, managed data is stored under the parent catalog's storage root, or under the metastore's
          root storage location when the catalog has none. Schemas in Delta Sharing catalogs cannot have a
          storage root, and schemas in a federated Hive metastore catalog must set one.

        :returns: :class:`SchemaInfo`
        """

        body = {}
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if comment is not None:
            body["comment"] = comment
        if custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = custom_max_retention_hours
        if name is not None:
            body["name"] = name
        if properties is not None:
            body["properties"] = properties
        if storage_root is not None:
            body["storage_root"] = storage_root
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/schemas", body=body, headers=headers)
        return SchemaInfo.from_dict(res)

    def delete(self, full_name: str, *, force: Optional[bool] = None):
        """Deletes the specified schema from the parent catalog. The caller must be the owner of the schema or an
        owner of the parent catalog.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param force: bool (optional)
          Force deletion even if the schema is not empty.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/schemas/{full_name}", query=query, headers=headers)

    def get(self, full_name: str, *, include_browse: Optional[bool] = None) -> SchemaInfo:
        """Gets the specified schema within the metastore. The caller must be a metastore admin, the owner of the
        schema, or a user that has the **USE_SCHEMA** privilege on the schema.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param include_browse: bool (optional)
          Whether to return the schema when the principal can only access selective metadata for it through
          the BROWSE privilege. The response then has browse_only set to true.

        :returns: :class:`SchemaInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/schemas/{full_name}", query=query, headers=headers)
        return SchemaInfo.from_dict(res)

    def list(
        self,
        catalog_name: str,
        *,
        include_browse: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[SchemaInfo]:
        """Gets an array of schemas for a catalog in the metastore. If the caller is the metastore admin or the
        owner of the parent catalog, all schemas for the catalog will be retrieved. Otherwise, only schemas
        owned by the caller (or for which the caller has the **USE_SCHEMA** privilege) will be retrieved.
        There is no guarantee of a specific ordering of the elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param catalog_name: str
          Parent catalog for schemas of interest.
        :param include_browse: bool (optional)
          Whether to include schemas for which the principal can only access selective metadata through the
          BROWSE privilege. Such schemas are returned with browse_only set to true.
        :param max_results: int (optional)
          Maximum number of schemas to return. If not set, all the schemas are returned (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`SchemaInfo`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_browse is not None:
            query["include_browse"] = include_browse
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/schemas", query=query, headers=headers)
            if "schemas" in json:
                for v in json["schemas"]:
                    yield SchemaInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        full_name: str,
        *,
        comment: Optional[str] = None,
        custom_max_retention_hours: Optional[int] = None,
        enable_predictive_optimization: Optional[EnablePredictiveOptimization] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        properties: Optional[Dict[str, str]] = None,
    ) -> SchemaInfo:
        """Updates a schema for a catalog. The caller must be the owner of the schema or a metastore admin. If
        the caller is a metastore admin, only the **owner** field can be changed in the update. If the
        **name** field must be updated, the caller must be a metastore admin or have the **CREATE_SCHEMA**
        privilege on the parent catalog.

        :param full_name: str
          Full name of the schema, in the form catalog_name.schema_name.
        :param comment: str (optional)
          User-provided free-form text description.
        :param custom_max_retention_hours: int (optional)
          Dropped objects in the schema remain recoverable for this number of hours before they are
          permanently purged. The value must be 0 or within the range allowed for the metastore. Schemas that
          do not set their own value inherit the parent catalog's value.
        :param enable_predictive_optimization: :class:`EnablePredictiveOptimization` (optional)
          Whether predictive optimization is enabled for this schema and the objects under it. Valid values
          are ENABLE, DISABLE, and INHERIT, where INHERIT applies the parent catalog's setting. New schemas
          start as INHERIT. It cannot be set when creating a schema; use the update method instead.
        :param new_name: str (optional)
          New name for the schema.
        :param owner: str (optional)
          The user or group that owns the schema. The creator becomes the owner, and the owner can be changed
          only through the update method.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.

        :returns: :class:`SchemaInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if custom_max_retention_hours is not None:
            body["custom_max_retention_hours"] = custom_max_retention_hours
        if enable_predictive_optimization is not None:
            body["enable_predictive_optimization"] = enable_predictive_optimization.value
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if properties is not None:
            body["properties"] = properties
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/schemas/{full_name}", body=body, headers=headers)
        return SchemaInfo.from_dict(res)


class SecretsUcAPI:
    """A secret is a Unity Catalog securable object that stores sensitive credential data (such as passwords,
    tokens, and keys) within a three-level namespace (**catalog_name.schema_name.secret_name**).

    Secrets can be managed using standard Unity Catalog permissions and are scoped to a schema within a
    catalog."""

    def __init__(self, api_client):
        self._api = api_client

    def create_secret(self, secret: Secret) -> Secret:
        """Creates a new secret in Unity Catalog.

        You must be the owner of the parent schema or have the **CREATE_SECRET** and **USE SCHEMA** privileges
        on the parent schema and **USE CATALOG** on the parent catalog.

        The secret is stored in the specified catalog and schema, and the **value** field contains the
        sensitive data to be securely stored.

        :param secret: :class:`Secret`
          The secret object to create. The **name**, **catalog_name**, **schema_name**, and **value** fields
          are required.

        :returns: :class:`Secret`
        """

        body = secret.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/secrets", body=body, headers=headers)
        return Secret.from_dict(res)

    def delete_secret(self, full_name: str):
        """Deletes a secret by its three-level (fully qualified) name.

        You must be the owner of the secret or a metastore admin.

        :param full_name: str
          The three-level (fully qualified) name of the secret (for example,
          **catalog_name.schema_name.secret_name**).


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/secrets/{full_name}", headers=headers)

    def get_secret(self, full_name: str, *, include_value: Optional[bool] = None) -> Secret:
        """Gets a secret by its three-level (fully qualified) name.

        You must be a metastore admin or the owner of the secret, or have the **MANAGE** privilege on the
        secret (together with **USE CATALOG** on its catalog and **USE SCHEMA** on its schema), on its schema
        (together with **USE CATALOG** on its catalog), or on its catalog. Alternatively, you can have the
        **READ_SECRET**, **WRITE_SECRET**, or **REFERENCE_SECRET** privilege on the secret, its schema, or its
        catalog, together with **USE CATALOG** on its catalog and **USE SCHEMA** on its schema.

        The secret value isn't returned by default. To retrieve it, set **include_value** to true in the
        request; this requires ownership of the secret or the **READ_SECRET** privilege.

        :param full_name: str
          The three-level (fully qualified) name of the secret (for example,
          **catalog_name.schema_name.secret_name**).
        :param include_value: bool (optional)
          Whether to include the secret value in the response. Defaults to false. Requires the **READ_SECRET**
          privilege.

        :returns: :class:`Secret`
        """

        query = {}
        if include_value is not None:
            query["include_value"] = include_value
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/secrets/{full_name}", query=query, headers=headers)
        return Secret.from_dict(res)

    def list_secrets(
        self,
        *,
        catalog_name: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        schema_name: Optional[str] = None,
    ) -> Iterator[Secret]:
        """Lists the secrets in a schema.

        With **USE CATALOG** on the catalog and **USE SCHEMA** on the schema, the response contains the
        secrets that you own or hold a privilege on. Metastore admins, principals with the **MANAGE**
        privilege on the catalog, and principals with the **MANAGE** privilege on the schema together with
        **USE CATALOG** on the catalog see every secret in the schema.

        Secrets are listed within a single schema, so both **catalog_name** and **schema_name** must be
        specified. Results are paginated; pass the **next_page_token** value from the response as
        **page_token** to retrieve the next page.

        :param catalog_name: str (optional)
          The name of the catalog under which to list secrets. Both **catalog_name** and **schema_name** must
          be specified together.
        :param page_size: int (optional)
          Maximum number of secrets to return.

          - If not specified, at most 1000 secrets are returned.
          - If set to a value greater than 0, the page length is the minimum of this value and 1000.
          - If set to 0, the page length is set to 1000.
          - If set to a value less than 0, an invalid parameter error is returned.
        :param page_token: str (optional)
          Opaque pagination token for the next page of results. Set it to the **next_page_token** value from
          the previous response.
        :param schema_name: str (optional)
          The name of the schema under which to list secrets. Both **catalog_name** and **schema_name** must
          be specified together.

        :returns: Iterator over :class:`Secret`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/secrets", query=query, headers=headers)
            if "secrets" in json:
                for v in json["secrets"]:
                    yield Secret.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update_secret(self, full_name: str, secret: Secret, update_mask: FieldMask) -> Secret:
        """Updates an existing secret in Unity Catalog.

        To change **value**, you must be the owner of the secret, or have the **WRITE_SECRET** privilege on it
        together with **USE CATALOG** on its catalog and **USE SCHEMA** on its schema. To change **comment**
        or **expire_time**, you must be the owner or have the **MANAGE** privilege on the secret (together
        with **USE CATALOG** on its catalog and **USE SCHEMA** on its schema), on its schema (together with
        **USE CATALOG** on its catalog), or on its catalog. To change **owner**, you must be the owner, a
        metastore admin, or have the **MANAGE** privilege on the secret (together with **USE CATALOG** on its
        catalog and **USE SCHEMA** on its schema), on its schema (together with **USE CATALOG** on its
        catalog), or on its catalog. A metastore admin can change only the **owner** field.

        Use the **update_mask** field to specify which fields to update.

        :param full_name: str
          The three-level (fully qualified) name of the secret (for example,
          **catalog_name.schema_name.secret_name**).
        :param secret: :class:`Secret`
          The secret object containing the fields to update. Only fields specified in **update_mask** will be
          updated.
        :param update_mask: FieldMask
          The field mask specifying which fields of the secret to update.

          - If **update_mask** is **"*"**, all fields specified in **secret** are updated.
          - To update individual fields, list them in **update_mask** and supply their values in **secret**.
            Supported fields: **value**, **comment**, **owner**, **expire_time**. To change the secret name,
            delete and recreate the secret.

        :returns: :class:`Secret`
        """

        body = secret.as_dict()
        query = {}
        if update_mask is not None:
            query["update_mask"] = update_mask.ToJsonString()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.1/unity-catalog/secrets/{full_name}", query=query, body=body, headers=headers
        )
        return Secret.from_dict(res)


class StorageCredentialsAPI:
    """A storage credential represents an authentication and authorization mechanism for accessing data stored on
    your cloud tenant. Each storage credential is subject to Unity Catalog access-control policies that
    control which users and groups can access the credential. If a user does not have access to a storage
    credential in Unity Catalog, the request fails and Unity Catalog does not attempt to authenticate to your
    cloud tenant on the user’s behalf.

    Databricks recommends using external locations rather than using storage credentials directly.

    To create storage credentials, you must be a Databricks account admin. The account admin who creates the
    storage credential can delegate ownership to another user or group to manage permissions on it."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        *,
        aws_iam_role: Optional[AwsIamRoleRequest] = None,
        azure_managed_identity: Optional[AzureManagedIdentityRequest] = None,
        azure_service_principal: Optional[AzureServicePrincipal] = None,
        cloudflare_api_token: Optional[CloudflareApiToken] = None,
        comment: Optional[str] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountRequest] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
    ) -> StorageCredentialInfo:
        """Creates a new storage credential.

        The caller must be a metastore admin or have the **CREATE_STORAGE_CREDENTIAL** privilege on the
        metastore.

        :param name: str
          The credential name. The name must be unique among storage and service credentials within the
          metastore.
        :param aws_iam_role: :class:`AwsIamRoleRequest` (optional)
          The AWS IAM role configuration.
        :param azure_managed_identity: :class:`AzureManagedIdentityRequest` (optional)
          The Azure managed identity configuration.
        :param azure_service_principal: :class:`AzureServicePrincipal` (optional)
          The Azure service principal configuration.
        :param cloudflare_api_token: :class:`CloudflareApiToken` (optional)
          The Cloudflare API token configuration.
        :param comment: str (optional)
          Comment associated with the credential.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccountRequest` (optional)
          The Databricks managed GCP service account configuration.
        :param read_only: bool (optional)
          Whether the credential is usable only for read operations. Only applicable when purpose is
          **STORAGE**.
        :param skip_validation: bool (optional)
          Supplying true to this argument skips validation of the created credential.

        :returns: :class:`StorageCredentialInfo`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if azure_service_principal is not None:
            body["azure_service_principal"] = azure_service_principal.as_dict()
        if cloudflare_api_token is not None:
            body["cloudflare_api_token"] = cloudflare_api_token.as_dict()
        if comment is not None:
            body["comment"] = comment
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if name is not None:
            body["name"] = name
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/storage-credentials", body=body, headers=headers)
        return StorageCredentialInfo.from_dict(res)

    def delete(self, name: str, *, force: Optional[bool] = None):
        """Deletes a storage credential from the metastore. The caller must be an owner of the storage
        credential.

        :param name: str
          Name of the storage credential.
        :param force: bool (optional)
          Force deletion even if there are dependent external locations or external tables.


        """

        query = {}
        if force is not None:
            query["force"] = force
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/storage-credentials/{name}", query=query, headers=headers)

    def get(self, name: str) -> StorageCredentialInfo:
        """Gets a storage credential from the metastore. The caller must be a metastore admin, the owner of the
        storage credential, or have some permission on the storage credential.

        :param name: str
          Name of the storage credential.

        :returns: :class:`StorageCredentialInfo`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/storage-credentials/{name}", headers=headers)
        return StorageCredentialInfo.from_dict(res)

    def list(
        self,
        *,
        include_unbound: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[StorageCredentialInfo]:
        """Gets an array of storage credentials (as **StorageCredentialInfo** objects). The array is limited to
        only those storage credentials the caller has permission to access. If the caller is a metastore
        admin, retrieval of credentials is unrestricted. There is no guarantee of a specific ordering of the
        elements in the array.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param include_unbound: bool (optional)
          Whether to include credentials not bound to the workspace. Effective only if the user has permission
          to update the credential–workspace binding.
        :param max_results: int (optional)
          Maximum number of storage credentials to return. If not set, all the storage credentials are
          returned (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`StorageCredentialInfo`
        """

        query = {}
        if include_unbound is not None:
            query["include_unbound"] = include_unbound
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/storage-credentials", query=query, headers=headers)
            if "storage_credentials" in json:
                for v in json["storage_credentials"]:
                    yield StorageCredentialInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        name: str,
        *,
        aws_iam_role: Optional[AwsIamRoleRequest] = None,
        azure_managed_identity: Optional[AzureManagedIdentityResponse] = None,
        azure_service_principal: Optional[AzureServicePrincipal] = None,
        cloudflare_api_token: Optional[CloudflareApiToken] = None,
        comment: Optional[str] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountRequest] = None,
        force: Optional[bool] = None,
        isolation_mode: Optional[IsolationMode] = None,
        new_name: Optional[str] = None,
        owner: Optional[str] = None,
        read_only: Optional[bool] = None,
        skip_validation: Optional[bool] = None,
    ) -> StorageCredentialInfo:
        """Updates a storage credential on the metastore.

        The caller must be the owner of the storage credential or a metastore admin. If the caller is a
        metastore admin, only the **owner** field can be changed.

        :param name: str
          Name of the storage credential.
        :param aws_iam_role: :class:`AwsIamRoleRequest` (optional)
          The AWS IAM role configuration.
        :param azure_managed_identity: :class:`AzureManagedIdentityResponse` (optional)
          The Azure managed identity configuration.
        :param azure_service_principal: :class:`AzureServicePrincipal` (optional)
          The Azure service principal configuration.
        :param cloudflare_api_token: :class:`CloudflareApiToken` (optional)
          The Cloudflare API token configuration.
        :param comment: str (optional)
          Comment associated with the credential.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccountRequest` (optional)
          The Databricks managed GCP service account configuration.
        :param force: bool (optional)
          Force update even if there are dependent external locations or external tables.
        :param isolation_mode: :class:`IsolationMode` (optional)
          Whether the current securable is accessible from all workspaces or a specific set of workspaces.
        :param new_name: str (optional)
          New name for the storage credential.
        :param owner: str (optional)
          Username of current owner of credential.
        :param read_only: bool (optional)
          Whether the credential is usable only for read operations. Only applicable when purpose is
          **STORAGE**.
        :param skip_validation: bool (optional)
          Supplying true to this argument skips validation of the updated credential.

        :returns: :class:`StorageCredentialInfo`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if azure_service_principal is not None:
            body["azure_service_principal"] = azure_service_principal.as_dict()
        if cloudflare_api_token is not None:
            body["cloudflare_api_token"] = cloudflare_api_token.as_dict()
        if comment is not None:
            body["comment"] = comment
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if force is not None:
            body["force"] = force
        if isolation_mode is not None:
            body["isolation_mode"] = isolation_mode.value
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        if read_only is not None:
            body["read_only"] = read_only
        if skip_validation is not None:
            body["skip_validation"] = skip_validation
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/storage-credentials/{name}", body=body, headers=headers)
        return StorageCredentialInfo.from_dict(res)

    def validate(
        self,
        *,
        aws_iam_role: Optional[AwsIamRoleRequest] = None,
        azure_managed_identity: Optional[AzureManagedIdentityRequest] = None,
        azure_service_principal: Optional[AzureServicePrincipal] = None,
        cloudflare_api_token: Optional[CloudflareApiToken] = None,
        databricks_gcp_service_account: Optional[DatabricksGcpServiceAccountRequest] = None,
        external_location_name: Optional[str] = None,
        read_only: Optional[bool] = None,
        storage_credential_name: Optional[str] = None,
        url: Optional[str] = None,
    ) -> ValidateStorageCredentialResponse:
        """Validates a storage credential. At least one of **external_location_name** and **url** need to be
        provided. If only one of them is provided, it will be used for validation. And if both are provided,
        the **url** will be used for validation, and **external_location_name** will be ignored when checking
        overlapping urls.

        The caller must be a metastore admin or the storage credential owner or have the
        **CREATE_EXTERNAL_LOCATION** privilege on the metastore and the storage credential.

        :param aws_iam_role: :class:`AwsIamRoleRequest` (optional)
          Deprecated: create a storage credential and pass its storage_credential_name instead. The AWS IAM
          role configuration.
        :param azure_managed_identity: :class:`AzureManagedIdentityRequest` (optional)
          Deprecated: create a storage credential and pass its storage_credential_name instead. The Azure
          managed identity configuration.
        :param azure_service_principal: :class:`AzureServicePrincipal` (optional)
          Deprecated: create a storage credential and pass its storage_credential_name instead. The Azure
          service principal configuration.
        :param cloudflare_api_token: :class:`CloudflareApiToken` (optional)
          Deprecated: create a storage credential and pass its storage_credential_name instead. The Cloudflare
          API token configuration.
        :param databricks_gcp_service_account: :class:`DatabricksGcpServiceAccountRequest` (optional)
          Deprecated: create a storage credential and pass its storage_credential_name instead. The Databricks
          created GCP service account configuration.
        :param external_location_name: str (optional)
          The name of an existing external location to validate.
        :param read_only: bool (optional)
          Whether the storage credential is only usable for read operations.
        :param storage_credential_name: str (optional)
          Required. The name of an existing credential or long-lived cloud credential to validate.
        :param url: str (optional)
          The external location url to validate.

        :returns: :class:`ValidateStorageCredentialResponse`
        """

        body = {}
        if aws_iam_role is not None:
            body["aws_iam_role"] = aws_iam_role.as_dict()
        if azure_managed_identity is not None:
            body["azure_managed_identity"] = azure_managed_identity.as_dict()
        if azure_service_principal is not None:
            body["azure_service_principal"] = azure_service_principal.as_dict()
        if cloudflare_api_token is not None:
            body["cloudflare_api_token"] = cloudflare_api_token.as_dict()
        if databricks_gcp_service_account is not None:
            body["databricks_gcp_service_account"] = databricks_gcp_service_account.as_dict()
        if external_location_name is not None:
            body["external_location_name"] = external_location_name
        if read_only is not None:
            body["read_only"] = read_only
        if storage_credential_name is not None:
            body["storage_credential_name"] = storage_credential_name
        if url is not None:
            body["url"] = url
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/validate-storage-credentials", body=body, headers=headers)
        return ValidateStorageCredentialResponse.from_dict(res)


class SystemSchemasAPI:
    """A system schema is a schema that lives within the system catalog. A system schema may contain information
    about customer usage of Unity Catalog such as audit logs, billing logs, and lineage information."""

    def __init__(self, api_client):
        self._api = api_client

    def disable(self, metastore_id: str, schema_name: str):
        """Disables the system schema and removes it from the system catalog. The caller must be an account admin
        or a metastore admin.

        :param metastore_id: str
          The metastore ID under which the system schema lives.
        :param schema_name: str
          Name of the system schema, without the catalog prefix.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "DELETE", f"/api/2.1/unity-catalog/metastores/{metastore_id}/systemschemas/{schema_name}", headers=headers
        )

    def enable(self, metastore_id: str, schema_name: str, *, catalog_name: Optional[str] = None):
        """Enables the system schema and adds it to the system catalog. The caller must be an account admin or a
        metastore admin.

        :param metastore_id: str
          The metastore ID under which the system schema lives.
        :param schema_name: str
          Name of the system schema, without the catalog prefix.
        :param catalog_name: str (optional)
          Name of the catalog in which to enable the system schema. The supported values are ``system`` and
          ``samples``. If not set, the system schema is enabled in the ``system`` catalog.


        """

        body = {}
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do(
            "PUT",
            f"/api/2.1/unity-catalog/metastores/{metastore_id}/systemschemas/{schema_name}",
            body=body,
            headers=headers,
        )

    def list(
        self, metastore_id: str, *, max_results: Optional[int] = None, page_token: Optional[str] = None
    ) -> Iterator[SystemSchemaInfo]:
        """Gets an array of system schemas for a metastore. The caller must be an account admin or a metastore
        admin.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param metastore_id: str
          The ID for the metastore in which the system schema resides.
        :param max_results: int (optional)
          Maximum number of schemas to return.

          - When set to 0, the page length is set to a server configured value (recommended);
          - When set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - When set to a value less than 0, an invalid parameter error is returned;
          - If not set, all the schemas are returned (not recommended).
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`SystemSchemaInfo`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do(
                "GET", f"/api/2.1/unity-catalog/metastores/{metastore_id}/systemschemas", query=query, headers=headers
            )
            if "schemas" in json:
                for v in json["schemas"]:
                    yield SystemSchemaInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]


class TableConstraintsAPI:
    """Primary key and foreign key constraints encode relationships between fields in tables.

    Primary and foreign keys are informational only and are not enforced. Foreign keys must reference a
    primary key in another table. This primary key is the parent constraint of the foreign key, and the table
    this primary key is on is the parent table of the foreign key. Similarly, the foreign key is the child
    constraint of its referenced primary key. The table of the foreign key is the child table of the primary
    key.

    You can declare primary keys and foreign keys as part of the table specification during table creation.
    You can also add or drop constraints on existing tables."""

    def __init__(self, api_client):
        self._api = api_client

    def create(self, full_name_arg: str, constraint: TableConstraint) -> TableConstraint:
        """Creates a new table constraint.

        For the table constraint creation to succeed, the user must satisfy both of these conditions:

        - the user must have the **USE_CATALOG** privilege on the table's parent catalog, the **USE_SCHEMA**
          privilege on the table's parent schema, and be the owner of the table.
        - if the new constraint is a **ForeignKeyConstraint**, the user must have the **USE_CATALOG**
          privilege on the referenced parent table's catalog, the **USE_SCHEMA** privilege on the referenced
          parent table's schema, and be the owner of the referenced parent table.

        :param full_name_arg: str
          The full name of the table referenced by the constraint.
        :param constraint: :class:`TableConstraint`

        :returns: :class:`TableConstraint`
        """

        body = {}
        if constraint is not None:
            body["constraint"] = constraint.as_dict()
        if full_name_arg is not None:
            body["full_name_arg"] = full_name_arg
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/constraints", body=body, headers=headers)
        return TableConstraint.from_dict(res)

    def delete(self, full_name: str, constraint_name: str, cascade: bool):
        """Deletes a table constraint.

        For the table constraint deletion to succeed, the user must satisfy both of these conditions:

        - the user must have the **USE_CATALOG** privilege on the table's parent catalog, the **USE_SCHEMA**
          privilege on the table's parent schema, and be the owner of the table.
        - if **cascade** argument is **true**, the user must have the following permissions on all of the
          child tables: the **USE_CATALOG** privilege on the table's catalog, the **USE_SCHEMA** privilege on
          the table's schema, and be the owner of the table.

        :param full_name: str
          Full name of the table referenced by the constraint.
        :param constraint_name: str
          The name of the constraint to delete.
        :param cascade: bool
          If true, try deleting all child constraints of the current constraint. If false, reject this
          operation if the current constraint has any child constraints.


        """

        query = {}
        if cascade is not None:
            query["cascade"] = cascade
        if constraint_name is not None:
            query["constraint_name"] = constraint_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/constraints/{full_name}", query=query, headers=headers)


class TablesAPI:
    """A table resides in the third layer of Unity Catalog’s three-level namespace. It contains rows of data.
    To create a table, users must have CREATE_TABLE and USE_SCHEMA permissions on the schema, and they must
    have the USE_CATALOG permission on its parent catalog. To query a table, users must have the SELECT
    permission on the table, and they must have the USE_CATALOG permission on its parent catalog and the
    USE_SCHEMA permission on its parent schema.

    A table can be managed or external. From an API perspective, a **VIEW** is a particular kind of table
    (rather than a managed or external table)."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        name: str,
        catalog_name: str,
        schema_name: str,
        table_type: TableType,
        data_source_format: DataSourceFormat,
        storage_location: str,
        *,
        columns: Optional[List[ColumnInfo]] = None,
        properties: Optional[Dict[str, str]] = None,
    ) -> TableInfo:
        """Creates a new table in the specified catalog and schema.

        To create an external delta table, the caller must have the **EXTERNAL_USE_SCHEMA** privilege on the
        parent schema and the **EXTERNAL_USE_LOCATION** privilege on the external location. These privileges
        must always be granted explicitly, and cannot be inherited through ownership or **ALL_PRIVILEGES**.

        Standard UC permissions needed to create tables still apply: **USE_CATALOG** on the parent catalog (or
        ownership of the parent catalog), **CREATE_TABLE** and **USE_SCHEMA** on the parent schema (or
        ownership of the parent schema), and **CREATE_EXTERNAL_TABLE** on external location.

        The **columns** field needs to be in a Spark compatible format, so we recommend you use Spark to
        create these tables. The API itself does not validate the correctness of the column spec. If the spec
        is not Spark compatible, the tables may not be readable by Databricks Runtime.

        NOTE: The Create Table API for external clients only supports creating **external delta tables**. The
        values shown in the respective enums are all values supported by Databricks, however for this specific
        Create Table API, only **table_type** **EXTERNAL** and **data_source_format** **DELTA** are supported.
        Additionally, column masks are not supported when creating tables through this API.

        :param name: str
          Name of table, relative to parent schema.
        :param catalog_name: str
          Name of parent catalog. Required for creation using catalog and schema names.
        :param schema_name: str
          Name of parent schema relative to its parent catalog. Required for creation using catalog and schema
          names.
        :param table_type: :class:`TableType`
          The type of the table. MANAGED tables store their data in storage that Unity Catalog manages,
          EXTERNAL tables store it in a registered external location, FOREIGN tables mirror objects of an
          external database through a connection, and the shallow clone types reference the data files of a
          base table. VIEW, MATERIALIZED_VIEW, STREAMING_TABLE and METRIC_VIEW are defined by a view
          definition. See https://docs.databricks.com/aws/en/tables/ for an overview of the table types.
        :param data_source_format: :class:`DataSourceFormat`
          The format of the data that backs the table, such as DELTA, PARQUET, CSV or JSON. Foreign tables
          report the external system that holds them, for example SNOWFLAKE_FORMAT or MYSQL_FORMAT.
        :param storage_location: str
          The cloud storage URL under which the data files of the table are stored. For an EXTERNAL table, it
          must be set on creation to a path within an existing external location. For a MANAGED table, the
          server assigns a path under the managed storage location of the parent schema, catalog or metastore
          and returns it in this field. Views have no storage location.
        :param columns: List[:class:`ColumnInfo`] (optional)
          The array of **ColumnInfo** definitions of the table's columns.
        :param properties: Dict[str,str] (optional)
          A map of key-value properties attached to the securable.

        :returns: :class:`TableInfo`
        """

        body = {}
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if columns is not None:
            body["columns"] = [v.as_dict() for v in columns]
        if data_source_format is not None:
            body["data_source_format"] = data_source_format.value
        if name is not None:
            body["name"] = name
        if properties is not None:
            body["properties"] = properties
        if schema_name is not None:
            body["schema_name"] = schema_name
        if storage_location is not None:
            body["storage_location"] = storage_location
        if table_type is not None:
            body["table_type"] = table_type.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/tables", body=body, headers=headers)
        return TableInfo.from_dict(res)

    def delete(self, full_name: str):
        """Deletes a table from the specified parent catalog and schema. The caller must be the owner of the
        parent catalog, have the **USE_CATALOG** privilege on the parent catalog and be the owner of the
        parent schema, or be the owner of the table and have the **USE_CATALOG** privilege on the parent
        catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param full_name: str
          Full name of the table.


        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/tables/{full_name}", headers=headers)

    def exists(self, full_name: str) -> TableExistsResponse:
        """Gets if a table exists in the metastore for a specific catalog and schema. The caller must satisfy one
        of the following requirements:

        - Be a metastore admin
        - Be the owner of the parent catalog
        - Be the owner of the parent schema and have the **USE_CATALOG** privilege on the parent catalog
        - Have the **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA** privilege on the
          parent schema, and either be the table owner or have the **SELECT** privilege on the table.
        - Have **BROWSE** privilege on the parent catalog
        - Have **BROWSE** privilege on the parent schema

        :param full_name: str
          Full name of the table.

        :returns: :class:`TableExistsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/tables/{full_name}/exists", headers=headers)
        return TableExistsResponse.from_dict(res)

    def get(
        self,
        full_name: str,
        *,
        include_browse: Optional[bool] = None,
        include_delta_metadata: Optional[bool] = None,
        include_manifest_capabilities: Optional[bool] = None,
    ) -> TableInfo:
        """Gets a table from the metastore for a specific catalog and schema. The caller must satisfy one of the
        following requirements:

        - Be a metastore admin
        - Be the owner of the parent catalog
        - Be the owner of the parent schema and have the **USE_CATALOG** privilege on the parent catalog
        - Have the **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA** privilege on the
          parent schema, and either be the table owner or have the **SELECT** privilege on the table.

        :param full_name: str
          Full name of the table.
        :param include_browse: bool (optional)
          Whether to include tables in the response for which the principal can only access selective metadata
          for.
        :param include_delta_metadata: bool (optional)
          Whether delta metadata should be included in the response.
        :param include_manifest_capabilities: bool (optional)
          Whether to include a manifest containing table capabilities in the response.

        :returns: :class:`TableInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        if include_delta_metadata is not None:
            query["include_delta_metadata"] = include_delta_metadata
        if include_manifest_capabilities is not None:
            query["include_manifest_capabilities"] = include_manifest_capabilities
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/tables/{full_name}", query=query, headers=headers)
        return TableInfo.from_dict(res)

    def list(
        self,
        catalog_name: str,
        schema_name: str,
        *,
        include_browse: Optional[bool] = None,
        include_manifest_capabilities: Optional[bool] = None,
        max_results: Optional[int] = None,
        omit_columns: Optional[bool] = None,
        omit_properties: Optional[bool] = None,
        omit_username: Optional[bool] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[TableInfo]:
        """Gets an array of all tables for the current metastore under the parent catalog and schema. The caller
        must be a metastore admin or an owner of (or have the **SELECT** privilege on) the table. For the
        latter case, the caller must also be the owner or have the **USE_CATALOG** privilege on the parent
        catalog and the **USE_SCHEMA** privilege on the parent schema. There is no guarantee of a specific
        ordering of the elements in the array.

        NOTE: **view_dependencies** and **table_constraints** are not returned by ListTables queries.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param catalog_name: str
          Name of parent catalog for tables of interest.
        :param schema_name: str
          Parent schema of tables.
        :param include_browse: bool (optional)
          Whether to include tables in the response for which the principal can only access selective metadata
          for.
        :param include_manifest_capabilities: bool (optional)
          Whether to include a manifest containing table capabilities in the response.
        :param max_results: int (optional)
          Maximum number of tables to return. If not set, all the tables are returned (not recommended).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - when set to 0, the page length is set to a server configured value (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param omit_columns: bool (optional)
          Whether to omit the columns of the table from the response or not.
        :param omit_properties: bool (optional)
          Whether to omit the properties of the table from the response or not.
        :param omit_username: bool (optional)
          Whether to omit the username of the table (e.g. owner, updated_by, created_by) from the response or
          not.
        :param page_token: str (optional)
          Opaque token to send for the next page of results (pagination).

        :returns: Iterator over :class:`TableInfo`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_browse is not None:
            query["include_browse"] = include_browse
        if include_manifest_capabilities is not None:
            query["include_manifest_capabilities"] = include_manifest_capabilities
        if max_results is not None:
            query["max_results"] = max_results
        if omit_columns is not None:
            query["omit_columns"] = omit_columns
        if omit_properties is not None:
            query["omit_properties"] = omit_properties
        if omit_username is not None:
            query["omit_username"] = omit_username
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/tables", query=query, headers=headers)
            if "tables" in json:
                for v in json["tables"]:
                    yield TableInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def list_summaries(
        self,
        catalog_name: str,
        *,
        include_manifest_capabilities: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
        schema_name_pattern: Optional[str] = None,
        table_name_pattern: Optional[str] = None,
    ) -> Iterator[TableSummary]:
        """Gets an array of summaries for tables for a schema and catalog within the metastore. The table
        summaries returned are either:

        - summaries for tables (within the current metastore and parent catalog and schema), when the user is
          a metastore admin, or:
        - summaries for tables and schemas (within the current metastore and parent catalog) for which the
          user has ownership or the **SELECT** privilege on the table and ownership or **USE_SCHEMA**
          privilege on the schema, provided that the user also has ownership or the **USE_CATALOG** privilege
          on the parent catalog.

        There is no guarantee of a specific ordering of the elements in the array.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param catalog_name: str
          Name of parent catalog for tables of interest.
        :param include_manifest_capabilities: bool (optional)
          Whether to include a manifest containing table capabilities in the response.
        :param max_results: int (optional)
          Maximum number of summaries for tables to return. If not set, the page length is set to a server
          configured value (10000, as of 1/5/2024).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (10000, as of 1/5/2024);
          - when set to 0, the page length is set to a server configured value (10000, as of 1/5/2024)
            (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.
        :param schema_name_pattern: str (optional)
          A sql LIKE pattern (% and _) for schema names. All schemas will be returned if not set or empty.
        :param table_name_pattern: str (optional)
          A sql LIKE pattern (% and _) for table names. All tables will be returned if not set or empty.

        :returns: Iterator over :class:`TableSummary`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_manifest_capabilities is not None:
            query["include_manifest_capabilities"] = include_manifest_capabilities
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name_pattern is not None:
            query["schema_name_pattern"] = schema_name_pattern
        if table_name_pattern is not None:
            query["table_name_pattern"] = table_name_pattern
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/table-summaries", query=query, headers=headers)
            if "tables" in json:
                for v in json["tables"]:
                    yield TableSummary.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(self, full_name: str, *, owner: Optional[str] = None):
        """Change the owner of the table. The caller must be the owner of the parent catalog, have the
        **USE_CATALOG** privilege on the parent catalog and be the owner of the parent schema, or be the owner
        of the table and have the **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA**
        privilege on the parent schema.

        :param full_name: str
          Full name of the table.
        :param owner: str (optional)
          The user or group that owns the table. The principal that creates the table becomes its owner.


        """

        body = {}
        if owner is not None:
            body["owner"] = owner
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("PATCH", f"/api/2.1/unity-catalog/tables/{full_name}", body=body, headers=headers)


class TemporaryPathCredentialsAPI:
    """Temporary Path Credentials are short-lived, downscoped credentials used to access external cloud storage
    locations registered in Databricks. These credentials provide secure and time-limited access to data in
    cloud environments such as AWS, Azure, and Google Cloud. Each cloud provider has its own type of
    credentials: AWS uses temporary session tokens through AWS Security Token Service (STS), Azure uses Shared
    Access Signatures (SAS) for its data storage services, and Google Cloud supports temporary credentials
    through OAuth 2.0.

    Temporary path credentials ensure that data access is limited in scope and duration, reducing the risk of
    unauthorized access or misuse. To use the temporary path credentials API, a metastore admin must enable
    the external_access_enabled flag (off by default) at the metastore level. A user must be granted the
    EXTERNAL USE LOCATION permission by the external location owner. For requests on existing external tables
    and external volumes, the user must also be granted the EXTERNAL USE SCHEMA permission at the schema level
    by the catalog owner.

    Note that EXTERNAL USE SCHEMA is a schema level permission that can only be granted by the catalog owner
    explicitly and is not included in schema ownership or ALL PRIVILEGES on the schema for security reasons.
    Similarly, EXTERNAL USE LOCATION is an external location level permission that can only be granted by the
    external location owner explicitly and is not included in external location ownership or ALL PRIVILEGES on
    the external location for security reasons."""

    def __init__(self, api_client):
        self._api = api_client

    def generate_temporary_path_credentials(
        self, url: str, operation: PathOperation, *, dry_run: Optional[bool] = None
    ) -> GenerateTemporaryPathCredentialResponse:
        """Get a short-lived credential for directly accessing cloud storage locations registered in Databricks.
        The Generate Temporary Path Credentials API is only supported for external storage paths, specifically
        external locations and external tables. Managed tables are not supported by this API. The metastore
        must have **external_access_enabled** flag set to true (default false). The caller must have the
        **EXTERNAL_USE_LOCATION** privilege on the external location; this privilege can only be granted by
        external location owners. For requests on existing external tables, the caller must also have the
        **EXTERNAL_USE_SCHEMA** privilege on the parent schema; this privilege can only be granted by catalog
        owners.

        :param url: str
          URL for path-based access.
        :param operation: :class:`PathOperation`
          The operation being performed on the path.
        :param dry_run: bool (optional)
          Optional. When set to true, the service will not validate that the generated credentials can perform
          write operations, therefore no new paths will be created and the response will not contain valid
          credentials. Defaults to false.

        :returns: :class:`GenerateTemporaryPathCredentialResponse`
        """

        body = {}
        if dry_run is not None:
            body["dry_run"] = dry_run
        if operation is not None:
            body["operation"] = operation.value
        if url is not None:
            body["url"] = url
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/unity-catalog/temporary-path-credentials", body=body, headers=headers)
        return GenerateTemporaryPathCredentialResponse.from_dict(res)


class TemporaryTableCredentialsAPI:
    """Temporary Table Credentials are short-lived, downscoped credentials used to access cloud storage locations
    where table data is stored in Databricks. These credentials provide secure and time-limited access to data
    in cloud environments such as AWS, Azure, and Google Cloud. Each cloud provider has its own type of
    credentials: AWS uses temporary session tokens through AWS Security Token Service (STS), Azure uses Shared
    Access Signatures (SAS) for its data storage services, and Google Cloud supports temporary credentials
    through OAuth 2.0.

    Temporary table credentials ensure that data access is limited in scope and duration, reducing the risk of
    unauthorized access or misuse. To use the temporary table credentials API, a metastore admin must enable
    the external_access_enabled flag (off by default) at the metastore level, and the user must be granted the
    EXTERNAL USE SCHEMA permission at the schema level by the catalog owner. Note that EXTERNAL USE SCHEMA is
    a schema level permission that can only be granted by the catalog owner explicitly and is not included in
    schema ownership or ALL PRIVILEGES on the schema for security reasons."""

    def __init__(self, api_client):
        self._api = api_client

    def generate_temporary_table_credentials(
        self, *, operation: Optional[TableOperation] = None, table_id: Optional[str] = None
    ) -> GenerateTemporaryTableCredentialResponse:
        """Get a short-lived credential for directly accessing the table data on cloud storage. The metastore
        must have **external_access_enabled** flag set to true (default false). The caller must have the
        **EXTERNAL_USE_SCHEMA** privilege on the parent schema and this privilege can only be granted by
        catalog owners.

        :param operation: :class:`TableOperation` (optional)
          The operation performed against the table data, either READ or READ_WRITE. If READ_WRITE is
          specified, the credentials returned will have write permissions, otherwise, it will be read only.
        :param table_id: str (optional)
          UUID of the table to read or write.

        :returns: :class:`GenerateTemporaryTableCredentialResponse`
        """

        body = {}
        if operation is not None:
            body["operation"] = operation.value
        if table_id is not None:
            body["table_id"] = table_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/unity-catalog/temporary-table-credentials", body=body, headers=headers)
        return GenerateTemporaryTableCredentialResponse.from_dict(res)


class TemporaryVolumeCredentialsAPI:
    """Temporary Volume Credentials are short-lived, downscoped credentials used to access cloud storage
    locations where volume data is stored in Databricks. These credentials provide secure and time-limited
    access to data in cloud environments such as AWS, Azure, and Google Cloud. Each cloud provider has its own
    type of credentials: AWS uses temporary session tokens through AWS Security Token Service (STS), Azure
    uses Shared Access Signatures (SAS) for its data storage services, and Google Cloud supports temporary
    credentials through OAuth 2.0.

    Temporary volume credentials ensure that data access is limited in scope and duration, reducing the risk
    of unauthorized access or misuse. To use the temporary volume credentials API, a metastore admin must
    enable the external_access_enabled flag (off by default) at the metastore level, and the user must be
    granted the EXTERNAL USE SCHEMA permission at the schema level by the catalog owner. Note that EXTERNAL
    USE SCHEMA is a schema level permission that can only be granted by the catalog owner explicitly and is
    not included in schema ownership or ALL PRIVILEGES on the schema for security reasons."""

    def __init__(self, api_client):
        self._api = api_client

    def generate_temporary_volume_credentials(
        self, *, operation: Optional[VolumeOperation] = None, volume_id: Optional[str] = None
    ) -> GenerateTemporaryVolumeCredentialResponse:
        """Get a short-lived credential for directly accessing the volume data on cloud storage. The metastore
        must have **external_access_enabled** flag set to true (default false). The caller must have the
        **EXTERNAL_USE_SCHEMA** privilege on the parent schema and this privilege can only be granted by
        catalog owners.

        :param operation: :class:`VolumeOperation` (optional)
          The operation performed against the volume data, either READ_VOLUME or WRITE_VOLUME. If WRITE_VOLUME
          is specified, the credentials returned will have write permissions, otherwise, it will be read only.
        :param volume_id: str (optional)
          Id of the volume to read or write.

        :returns: :class:`GenerateTemporaryVolumeCredentialResponse`
        """

        body = {}
        if operation is not None:
            body["operation"] = operation.value
        if volume_id is not None:
            body["volume_id"] = volume_id
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/unity-catalog/temporary-volume-credentials", body=body, headers=headers)
        return GenerateTemporaryVolumeCredentialResponse.from_dict(res)


class VolumesAPI:
    """Volumes are a Unity Catalog (UC) capability for accessing, storing, governing, organizing, and processing
    files. Use cases include running machine learning on unstructured data such as image, audio, video, or PDF
    files, organizing data sets during the data exploration stages in data science, working with libraries
    that require access to the local file system on cluster machines, storing library and config files of
    arbitrary formats such as .whl or .txt centrally and providing secure access to those files across
    workspaces, or transforming and querying non-tabular data files in ETL."""

    def __init__(self, api_client):
        self._api = api_client

    def create(
        self,
        catalog_name: str,
        schema_name: str,
        name: str,
        volume_type: VolumeType,
        *,
        comment: Optional[str] = None,
        storage_location: Optional[str] = None,
    ) -> VolumeInfo:
        """Creates a new volume.

        The user could create either an external volume or a managed volume. An external volume will be
        created in the specified external location, while a managed volume will be located in the default
        location which is specified by the parent schema, or the parent catalog, or the Metastore.

        For the volume creation to succeed, the user must satisfy the following conditions:

        - The caller must be a metastore admin, or be the owner of the parent catalog and schema, or have the
          **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA** privilege on the parent
          schema.
        - The caller must have **CREATE VOLUME** privilege on the parent schema.

        For an external volume, the following conditions must also be satisfied:

        - The caller must have **CREATE EXTERNAL VOLUME** privilege on the external location.
        - There are no other tables, nor volumes existing in the specified storage location.
        - The specified storage location is not under the location of other tables, nor volumes, or catalogs
          or schemas.

        :param catalog_name: str
          The name of the catalog where the schema and the volume are
        :param schema_name: str
          The name of the schema where the volume is
        :param name: str
          The name of the volume
        :param volume_type: :class:`VolumeType`
          The type of the volume. An external volume is located in the specified external location. A managed
          volume is located in the default location which is specified by the parent schema, or the parent
          catalog, or the Metastore. `Learn more
          <https://docs.databricks.com/aws/en/volumes/managed-vs-external>`__
        :param comment: str (optional)
          The comment attached to the volume
        :param storage_location: str (optional)
          The cloud storage URL where the files of the volume are stored. For an external volume, it must be
          set on creation to a path within an existing external location. For a managed volume, it must be
          omitted on creation; the volume is placed under the managed storage location of the parent schema,
          catalog, or metastore, and the assigned path is returned in this field.

        :returns: :class:`VolumeInfo`
        """

        body = {}
        if catalog_name is not None:
            body["catalog_name"] = catalog_name
        if comment is not None:
            body["comment"] = comment
        if name is not None:
            body["name"] = name
        if schema_name is not None:
            body["schema_name"] = schema_name
        if storage_location is not None:
            body["storage_location"] = storage_location
        if volume_type is not None:
            body["volume_type"] = volume_type.value
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.1/unity-catalog/volumes", body=body, headers=headers)
        return VolumeInfo.from_dict(res)

    def delete(self, name: str):
        """Deletes a volume from the specified parent catalog and schema.

        The caller must be a metastore admin or an owner of the volume. For the latter case, the caller must
        also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA**
        privilege on the parent schema.

        :param name: str
          The three-level (fully qualified) name of the volume


        """

        headers = {}

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        self._api.do("DELETE", f"/api/2.1/unity-catalog/volumes/{name}", headers=headers)

    def list(
        self,
        catalog_name: str,
        schema_name: str,
        *,
        include_browse: Optional[bool] = None,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[VolumeInfo]:
        """Gets an array of volumes for the current metastore under the parent catalog and schema.

        The returned volumes are filtered based on the privileges of the calling user. For example, the
        metastore admin is able to list all the volumes. A regular user needs to be the owner or have the
        **READ VOLUME** privilege on the volume to receive the volumes in the response. For the latter case,
        the caller must also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the
        **USE_SCHEMA** privilege on the parent schema.

        There is no guarantee of a specific ordering of the elements in the array.

        PAGINATION BEHAVIOR: The API is by default paginated, a page may contain zero results while still
        providing a next_page_token. Clients must continue reading pages until next_page_token is absent,
        which is the only indication that the end of results has been reached.

        :param catalog_name: str
          The name of the catalog that contains the schema.
        :param schema_name: str
          The name of the schema whose volumes are listed.
        :param include_browse: bool (optional)
          Whether to include volumes for which the principal can only access selective metadata through the
          BROWSE privilege.
        :param max_results: int (optional)
          Maximum number of volumes to return (page length).

          If not set, the page length is set to a server configured value (10000, as of 1/29/2024).

          - when set to a value greater than 0, the page length is the minimum of this value and a server
            configured value (10000, as of 1/29/2024);
          - when set to 0, the page length is set to a server configured value (10000, as of 1/29/2024)
            (recommended);
          - when set to a value less than 0, an invalid parameter error is returned;

          Note: this parameter controls only the maximum number of volumes to return. The actual number of
          volumes returned in a page may be smaller than this value, including 0, even if there are more
          pages.
        :param page_token: str (optional)
          Opaque token returned by a previous request. It must be included in the request to retrieve the next
          page of results (pagination).

        :returns: Iterator over :class:`VolumeInfo`
        """

        query = {}
        if catalog_name is not None:
            query["catalog_name"] = catalog_name
        if include_browse is not None:
            query["include_browse"] = include_browse
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        if schema_name is not None:
            query["schema_name"] = schema_name
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.1/unity-catalog/volumes", query=query, headers=headers)
            if "volumes" in json:
                for v in json["volumes"]:
                    yield VolumeInfo.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def read(self, name: str, *, include_browse: Optional[bool] = None) -> VolumeInfo:
        """Gets a volume from the metastore for a specific catalog and schema.

        The caller must be a metastore admin or an owner of (or have the **READ VOLUME** privilege on) the
        volume. For the latter case, the caller must also be the owner or have the **USE_CATALOG** privilege
        on the parent catalog and the **USE_SCHEMA** privilege on the parent schema.

        :param name: str
          The fully qualified name of the volume.
        :param include_browse: bool (optional)
          Whether to include volumes for which the principal can only access selective metadata through the
          BROWSE privilege.

        :returns: :class:`VolumeInfo`
        """

        query = {}
        if include_browse is not None:
            query["include_browse"] = include_browse
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/volumes/{name}", query=query, headers=headers)
        return VolumeInfo.from_dict(res)

    def update(
        self, name: str, *, comment: Optional[str] = None, new_name: Optional[str] = None, owner: Optional[str] = None
    ) -> VolumeInfo:
        """Updates the specified volume under the specified parent catalog and schema.

        The caller must be a metastore admin or an owner of the volume. For the latter case, the caller must
        also be the owner or have the **USE_CATALOG** privilege on the parent catalog and the **USE_SCHEMA**
        privilege on the parent schema.

        Currently only the name, the owner, or the comment of the volume can be updated.

        :param name: str
          The three-level (fully qualified) name of the volume
        :param comment: str (optional)
          The comment attached to the volume
        :param new_name: str (optional)
          The new name for the volume. Set it to rename the volume.
        :param owner: str (optional)
          The user or group that owns the volume. The user who creates a volume becomes its owner; the owner
          can be changed afterwards with an update.

        :returns: :class:`VolumeInfo`
        """

        body = {}
        if comment is not None:
            body["comment"] = comment
        if new_name is not None:
            body["new_name"] = new_name
        if owner is not None:
            body["owner"] = owner
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("PATCH", f"/api/2.1/unity-catalog/volumes/{name}", body=body, headers=headers)
        return VolumeInfo.from_dict(res)


class WorkspaceBindingsAPI:
    """A securable in Databricks can be configured as **OPEN** or **ISOLATED**. An **OPEN** securable can be
    accessed from any workspace, while an **ISOLATED** securable can only be accessed from a configured list
    of workspaces. This API allows you to configure (bind) securables to workspaces.

    NOTE: The **isolation_mode** is configured for the securable itself (using its Update method) and the
    workspace bindings are only consulted when the securable's **isolation_mode** is set to **ISOLATED**.

    A securable's workspace bindings can be configured by a metastore admin or the owner of the securable.

    The original path (/api/2.1/unity-catalog/workspace-bindings/catalogs/{name}) is deprecated. Use the new
    path (/api/2.1/unity-catalog/bindings/{securable_type}/{securable_name}), which introduces the ability to
    bind a securable in READ_ONLY mode (catalogs only).

    Securable types that support binding:

    - catalog
    - storage_credential
    - credential
    - external_location"""

    def __init__(self, api_client):
        self._api = api_client

    def get(self, name: str) -> GetCatalogWorkspaceBindingsResponse:
        """Gets workspace bindings of the catalog. The caller must be a metastore admin or an owner of the
        catalog.

        :param name: str
          The name of the catalog.

        :returns: :class:`GetCatalogWorkspaceBindingsResponse`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.1/unity-catalog/workspace-bindings/catalogs/{name}", headers=headers)
        return GetCatalogWorkspaceBindingsResponse.from_dict(res)

    def get_bindings(
        self,
        securable_type: str,
        securable_name: str,
        *,
        max_results: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> Iterator[WorkspaceBinding]:
        """Gets workspace bindings of the securable. The caller must be a metastore admin or an owner of the
        securable.

        NOTE: we recommend using max_results=0 to use the paginated version of this API. Unpaginated calls
        will be deprecated soon.

        PAGINATION BEHAVIOR: When using pagination (max_results >= 0), a page may contain zero results while
        still providing a next_page_token. Clients must continue reading pages until next_page_token is
        absent, which is the only indication that the end of results has been reached.

        :param securable_type: str
          The type of the securable to bind to a workspace (catalog, storage_credential, credential, or
          external_location).
        :param securable_name: str
          The name of the securable.
        :param max_results: int (optional)
          Maximum number of workspace bindings to return.

          - When set to 0, the page length is set to a server configured value (recommended);
          - When set to a value greater than 0, the page length is the minimum of this value and a server
            configured value;
          - When set to a value less than 0, an invalid parameter error is returned;
          - If not set, all the workspace bindings are returned (not recommended).
        :param page_token: str (optional)
          Opaque pagination token to go to next page based on previous query.

        :returns: Iterator over :class:`WorkspaceBinding`
        """

        query = {}
        if max_results is not None:
            query["max_results"] = max_results
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        if "max_results" not in query:
            query["max_results"] = 0
        while True:
            json = self._api.do(
                "GET",
                f"/api/2.1/unity-catalog/bindings/{securable_type}/{securable_name}",
                query=query,
                headers=headers,
            )
            if "bindings" in json:
                for v in json["bindings"]:
                    yield WorkspaceBinding.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]

    def update(
        self,
        name: str,
        *,
        assign_workspaces: Optional[List[int]] = None,
        unassign_workspaces: Optional[List[int]] = None,
    ) -> UpdateCatalogWorkspaceBindingsResponse:
        """Updates workspace bindings of the catalog. The caller must be a metastore admin or an owner of the
        catalog.

        :param name: str
          The name of the catalog.
        :param assign_workspaces: List[int] (optional)
          The IDs of the workspaces to bind to the catalog.
        :param unassign_workspaces: List[int] (optional)
          The IDs of the workspaces to unbind from the catalog.

        :returns: :class:`UpdateCatalogWorkspaceBindingsResponse`
        """

        body = {}
        if assign_workspaces is not None:
            body["assign_workspaces"] = [v for v in assign_workspaces]
        if unassign_workspaces is not None:
            body["unassign_workspaces"] = [v for v in unassign_workspaces]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.1/unity-catalog/workspace-bindings/catalogs/{name}", body=body, headers=headers
        )
        return UpdateCatalogWorkspaceBindingsResponse.from_dict(res)

    def update_bindings(
        self,
        securable_type: str,
        securable_name: str,
        *,
        add: Optional[List[WorkspaceBinding]] = None,
        remove: Optional[List[WorkspaceBinding]] = None,
    ) -> UpdateWorkspaceBindingsResponse:
        """Updates workspace bindings of the securable. The caller must be a metastore admin or an owner of the
        securable.

        :param securable_type: str
          The type of the securable to bind to a workspace (catalog, storage_credential, credential, or
          external_location).
        :param securable_name: str
          The name of the securable.
        :param add: List[:class:`WorkspaceBinding`] (optional)
          List of workspace bindings to add. If a binding for the workspace already exists with a different
          binding_type, adding it again with a new binding_type will update the existing binding (e.g., from
          READ_WRITE to READ_ONLY).
        :param remove: List[:class:`WorkspaceBinding`] (optional)
          List of workspace bindings to remove.

        :returns: :class:`UpdateWorkspaceBindingsResponse`
        """

        body = {}
        if add is not None:
            body["add"] = [v.as_dict() for v in add]
        if remove is not None:
            body["remove"] = [v.as_dict() for v in remove]
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do(
            "PATCH", f"/api/2.1/unity-catalog/bindings/{securable_type}/{securable_name}", body=body, headers=headers
        )
        return UpdateWorkspaceBindingsResponse.from_dict(res)
