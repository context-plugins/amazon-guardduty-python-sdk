from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IncrementalScanDetails(SdkBaseModel):
    baseline_resource_arn: str = Field(alias="BaselineResourceArn")
    """Amazon Resource Name (ARN) of the baseline resource used for incremental scanning. The scan will only process
    changes since this baseline resource was created."""


class IncrementalScanDetailsDict(TypedDict):
    baseline_resource_arn: str
