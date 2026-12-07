from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unprocessed_data_sources_result import UnprocessedDataSourcesResult, UnprocessedDataSourcesResultDict


class CreateDetectorResponse(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="DetectorId")
    """The unique ID of the created detector."""

    unprocessed_data_sources: Optional[UnprocessedDataSourcesResult] = Field(
        default=UNSET, alias="UnprocessedDataSources"
    )


class CreateDetectorResponseDict(TypedDict):
    detector_id: NotRequired[str]
    unprocessed_data_sources: NotRequired[UnprocessedDataSourcesResultDict]
