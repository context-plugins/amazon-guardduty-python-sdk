from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScannedResourceType(str, Enum):
    """The resource type of the scanned resource."""

    EBS_RECOVERY_POINT = "EBS_RECOVERY_POINT"
    EBS_SNAPSHOT = "EBS_SNAPSHOT"
    EBS_VOLUME = "EBS_VOLUME"
    EC2_AMI = "EC2_AMI"
    EC2_INSTANCE = "EC2_INSTANCE"
    EC2_RECOVERY_POINT = "EC2_RECOVERY_POINT"
    S3_RECOVERY_POINT = "S3_RECOVERY_POINT"
    S3_BUCKET = "S3_BUCKET"
    S3_POINT_IN_TIME_RECOVERY = "S3_POINT_IN_TIME_RECOVERY"

    __str__ = str.__str__


ScannedResourceTypeOrStr: TypeAlias = Annotated[ScannedResourceType | str, open_enum_validator(ScannedResourceType)]
