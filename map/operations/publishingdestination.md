<!-- Generated file — do not edit; regenerated with the SDK. -->

# Publishingdestination — operations

Accessor: `client.publishingdestination` · Source: `amazon_guardduty/apis/publishingdestination.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.publishingdestination.create_publishing_destination2

- **Route**: `POST /detector/{DetectorId}/publishingDestination`
- **Auth**: `sigv4`
- **Signature**: `def create_publishing_destination2(detector_id: str, *, body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `body` — JSON body
- **Returns (parsed)**: `CreatePublishingDestinationResponse`
- **Returns (raw)**: `ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestination2ErrorBody]`
- **Error**: `CreatePublishingDestination2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorPublishingDestinationRequest` | `amazon_guardduty/models/detector_publishing_destination_request.py` |
| `DetectorPublishingDestinationRequestDict` | `amazon_guardduty/models/detector_publishing_destination_request.py` |
| `CreatePublishingDestinationResponse` | `amazon_guardduty/models/create_publishing_destination_response.py` |
| `CreatePublishingDestination2ErrorBody` | `amazon_guardduty/errors/create_publishing_destination2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.publishingdestination.delete_publishing_destination2

- **Route**: `DELETE /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_publishing_destination2(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePublishingDestination2ErrorBody]`
- **Error**: `DeletePublishingDestination2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePublishingDestination2ErrorBody` | `amazon_guardduty/errors/delete_publishing_destination2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.publishingdestination.describe_publishing_destination2

- **Route**: `GET /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_publishing_destination2(detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId`
- **Returns (parsed)**: `DescribePublishingDestinationResponse`
- **Returns (raw)**: `ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestination2ErrorBody]`
- **Error**: `DescribePublishingDestination2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePublishingDestinationResponse` | `amazon_guardduty/models/describe_publishing_destination_response.py` |
| `DescribePublishingDestination2ErrorBody` | `amazon_guardduty/errors/describe_publishing_destination2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.publishingdestination.list_publishing_destinations2

- **Route**: `GET /detector/{DetectorId}/publishingDestination`
- **Auth**: `sigv4`
- **Signature**: `def list_publishing_destinations2(detector_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`
- **Params**: `detector_id` — path `DetectorId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPublishingDestinationsResponse`
- **Returns (raw)**: `ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinations2ErrorBody]`
- **Error**: `ListPublishingDestinations2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPublishingDestinationsResponse` | `amazon_guardduty/models/list_publishing_destinations_response.py` |
| `ListPublishingDestinations2ErrorBody` | `amazon_guardduty/errors/list_publishing_destinations2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

### client.publishingdestination.update_publishing_destination2

- **Route**: `POST /detector/{DetectorId}/publishingDestination/{DestinationId}`
- **Auth**: `sigv4`
- **Signature**: `def update_publishing_destination2(detector_id: str, destination_id: str, *, body: DetectorPublishingDestinationRequestUpdatePublishingDestination | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `detector_id`, `destination_id`
- **Params**: `detector_id` — path `DetectorId` · `destination_id` — path `DestinationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePublishingDestination2ErrorBody]`
- **Error**: `UpdatePublishingDestination2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectorPublishingDestinationRequestUpdatePublishingDestination` | `amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py` |
| `DetectorPublishingDestinationRequestUpdatePublishingDestinationDict` | `amazon_guardduty/models/detector_publishing_destination_request_update_publishing_destination.py` |
| `UpdatePublishingDestination2ErrorBody` | `amazon_guardduty/errors/update_publishing_destination2_error.py` |
| `BadRequestException` | `amazon_guardduty/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_guardduty/models/internal_server_error_exception.py` |

