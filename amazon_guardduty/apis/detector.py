from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.accept_administrator_invitation2_error import (
    AcceptAdministratorInvitation2ErrorBody,
    accept_administrator_invitation2_error_mapper,
)
from ..errors.accept_invitation_error import AcceptInvitationErrorBody, accept_invitation_error_mapper
from ..errors.archive_findings_error import ArchiveFindingsErrorBody, archive_findings_error_mapper
from ..errors.create_detector_error import CreateDetectorErrorBody, create_detector_error_mapper
from ..errors.create_filter_error import CreateFilterErrorBody, create_filter_error_mapper
from ..errors.create_ip_set_error import CreateIpSetErrorBody, create_ip_set_error_mapper
from ..errors.create_members_error import CreateMembersErrorBody, create_members_error_mapper
from ..errors.create_publishing_destination_error import (
    CreatePublishingDestinationErrorBody,
    create_publishing_destination_error_mapper,
)
from ..errors.create_sample_findings_error import CreateSampleFindingsErrorBody, create_sample_findings_error_mapper
from ..errors.create_threat_intel_set_error import CreateThreatIntelSetErrorBody, create_threat_intel_set_error_mapper
from ..errors.delete_detector_error import DeleteDetectorErrorBody, delete_detector_error_mapper
from ..errors.delete_filter_error import DeleteFilterErrorBody, delete_filter_error_mapper
from ..errors.delete_ip_set_error import DeleteIpSetErrorBody, delete_ip_set_error_mapper
from ..errors.delete_members_error import DeleteMembersErrorBody, delete_members_error_mapper
from ..errors.delete_publishing_destination_error import (
    DeletePublishingDestinationErrorBody,
    delete_publishing_destination_error_mapper,
)
from ..errors.delete_threat_intel_set_error import DeleteThreatIntelSetErrorBody, delete_threat_intel_set_error_mapper
from ..errors.describe_malware_scans_error import DescribeMalwareScansErrorBody, describe_malware_scans_error_mapper
from ..errors.describe_organization_configuration2_error import (
    DescribeOrganizationConfiguration2ErrorBody,
    describe_organization_configuration2_error_mapper,
)
from ..errors.describe_publishing_destination_error import (
    DescribePublishingDestinationErrorBody,
    describe_publishing_destination_error_mapper,
)
from ..errors.disassociate_from_administrator_account2_error import (
    DisassociateFromAdministratorAccount2ErrorBody,
    disassociate_from_administrator_account2_error_mapper,
)
from ..errors.disassociate_from_master_account_error import (
    DisassociateFromMasterAccountErrorBody,
    disassociate_from_master_account_error_mapper,
)
from ..errors.disassociate_members_error import DisassociateMembersErrorBody, disassociate_members_error_mapper
from ..errors.get_administrator_account2_error import (
    GetAdministratorAccount2ErrorBody,
    get_administrator_account2_error_mapper,
)
from ..errors.get_coverage_statistics_error import GetCoverageStatisticsErrorBody, get_coverage_statistics_error_mapper
from ..errors.get_detector_error import GetDetectorErrorBody, get_detector_error_mapper
from ..errors.get_filter_error import GetFilterErrorBody, get_filter_error_mapper
from ..errors.get_findings_error import GetFindingsErrorBody, get_findings_error_mapper
from ..errors.get_findings_statistics_error import GetFindingsStatisticsErrorBody, get_findings_statistics_error_mapper
from ..errors.get_ip_set_error import GetIpSetErrorBody, get_ip_set_error_mapper
from ..errors.get_malware_scan_settings_error import (
    GetMalwareScanSettingsErrorBody,
    get_malware_scan_settings_error_mapper,
)
from ..errors.get_master_account_error import GetMasterAccountErrorBody, get_master_account_error_mapper
from ..errors.get_member_detectors_error import GetMemberDetectorsErrorBody, get_member_detectors_error_mapper
from ..errors.get_members_error import GetMembersErrorBody, get_members_error_mapper
from ..errors.get_remaining_free_trial_days_error import (
    GetRemainingFreeTrialDaysErrorBody,
    get_remaining_free_trial_days_error_mapper,
)
from ..errors.get_threat_intel_set_error import GetThreatIntelSetErrorBody, get_threat_intel_set_error_mapper
from ..errors.get_usage_statistics_error import GetUsageStatisticsErrorBody, get_usage_statistics_error_mapper
from ..errors.invite_members_error import InviteMembersErrorBody, invite_members_error_mapper
from ..errors.list_coverage_error import ListCoverageErrorBody, list_coverage_error_mapper
from ..errors.list_detectors_error import ListDetectorsErrorBody, list_detectors_error_mapper
from ..errors.list_filters_error import ListFiltersErrorBody, list_filters_error_mapper
from ..errors.list_findings_error import ListFindingsErrorBody, list_findings_error_mapper
from ..errors.list_ip_sets_error import ListIpSetsErrorBody, list_ip_sets_error_mapper
from ..errors.list_members_error import ListMembersErrorBody, list_members_error_mapper
from ..errors.list_publishing_destinations_error import (
    ListPublishingDestinationsErrorBody,
    list_publishing_destinations_error_mapper,
)
from ..errors.list_threat_intel_sets_error import ListThreatIntelSetsErrorBody, list_threat_intel_sets_error_mapper
from ..errors.start_monitoring_members_error import (
    StartMonitoringMembersErrorBody,
    start_monitoring_members_error_mapper,
)
from ..errors.stop_monitoring_members_error import StopMonitoringMembersErrorBody, stop_monitoring_members_error_mapper
from ..errors.unarchive_findings_error import UnarchiveFindingsErrorBody, unarchive_findings_error_mapper
from ..errors.update_detector_error import UpdateDetectorErrorBody, update_detector_error_mapper
from ..errors.update_filter_error import UpdateFilterErrorBody, update_filter_error_mapper
from ..errors.update_findings_feedback_error import (
    UpdateFindingsFeedbackErrorBody,
    update_findings_feedback_error_mapper,
)
from ..errors.update_ip_set_error import UpdateIpSetErrorBody, update_ip_set_error_mapper
from ..errors.update_malware_scan_settings_error import (
    UpdateMalwareScanSettingsErrorBody,
    update_malware_scan_settings_error_mapper,
)
from ..errors.update_member_detectors_error import UpdateMemberDetectorsErrorBody, update_member_detectors_error_mapper
from ..errors.update_organization_configuration2_error import (
    UpdateOrganizationConfiguration2ErrorBody,
    update_organization_configuration2_error_mapper,
)
from ..errors.update_publishing_destination_error import (
    UpdatePublishingDestinationErrorBody,
    update_publishing_destination_error_mapper,
)
from ..errors.update_threat_intel_set_error import UpdateThreatIntelSetErrorBody, update_threat_intel_set_error_mapper
from ..models.create_detector_response import CreateDetectorResponse
from ..models.create_filter_response import CreateFilterResponse
from ..models.create_ip_set_response import CreateIpSetResponse
from ..models.create_members_response import CreateMembersResponse
from ..models.create_publishing_destination_response import CreatePublishingDestinationResponse
from ..models.create_threat_intel_set_response import CreateThreatIntelSetResponse
from ..models.delete_members_response import DeleteMembersResponse
from ..models.describe_malware_scans_response import DescribeMalwareScansResponse
from ..models.describe_organization_configuration_response import DescribeOrganizationConfigurationResponse
from ..models.describe_publishing_destination_response import DescribePublishingDestinationResponse
from ..models.detector_admin_request import DetectorAdminRequest, DetectorAdminRequestDict
from ..models.detector_administrator_request import DetectorAdministratorRequest, DetectorAdministratorRequestDict
from ..models.detector_coverage_request import DetectorCoverageRequest, DetectorCoverageRequestDict
from ..models.detector_coverage_statistics_request import (
    DetectorCoverageStatisticsRequest,
    DetectorCoverageStatisticsRequestDict,
)
from ..models.detector_filter_request import DetectorFilterRequest, DetectorFilterRequestDict
from ..models.detector_filter_request_update_filter import (
    DetectorFilterRequestUpdateFilter,
    DetectorFilterRequestUpdateFilterDict,
)
from ..models.detector_findings_archive_request import (
    DetectorFindingsArchiveRequest,
    DetectorFindingsArchiveRequestDict,
)
from ..models.detector_findings_create_request import DetectorFindingsCreateRequest, DetectorFindingsCreateRequestDict
from ..models.detector_findings_feedback_request import (
    DetectorFindingsFeedbackRequest,
    DetectorFindingsFeedbackRequestDict,
)
from ..models.detector_findings_get_request import DetectorFindingsGetRequest, DetectorFindingsGetRequestDict
from ..models.detector_findings_request import DetectorFindingsRequest, DetectorFindingsRequestDict
from ..models.detector_findings_statistics_request import (
    DetectorFindingsStatisticsRequest,
    DetectorFindingsStatisticsRequestDict,
)
from ..models.detector_findings_unarchive_request import (
    DetectorFindingsUnarchiveRequest,
    DetectorFindingsUnarchiveRequestDict,
)
from ..models.detector_free_trial_days_remaining_request import (
    DetectorFreeTrialDaysRemainingRequest,
    DetectorFreeTrialDaysRemainingRequestDict,
)
from ..models.detector_ipset_request import DetectorIpsetRequest, DetectorIpsetRequestDict
from ..models.detector_ipset_request_update_ip_set import (
    DetectorIpsetRequestUpdateIpSet,
    DetectorIpsetRequestUpdateIpSetDict,
)
from ..models.detector_malware_scans_request import DetectorMalwareScansRequest, DetectorMalwareScansRequestDict
from ..models.detector_master_request import DetectorMasterRequest, DetectorMasterRequestDict
from ..models.detector_member_delete_request import DetectorMemberDeleteRequest, DetectorMemberDeleteRequestDict
from ..models.detector_member_detector_get_request import (
    DetectorMemberDetectorGetRequest,
    DetectorMemberDetectorGetRequestDict,
)
from ..models.detector_member_detector_update_request import (
    DetectorMemberDetectorUpdateRequest,
    DetectorMemberDetectorUpdateRequestDict,
)
from ..models.detector_member_disassociate_request import (
    DetectorMemberDisassociateRequest,
    DetectorMemberDisassociateRequestDict,
)
from ..models.detector_member_get_request import DetectorMemberGetRequest, DetectorMemberGetRequestDict
from ..models.detector_member_invite_request import DetectorMemberInviteRequest, DetectorMemberInviteRequestDict
from ..models.detector_member_request import DetectorMemberRequest, DetectorMemberRequestDict
from ..models.detector_member_start_request import DetectorMemberStartRequest, DetectorMemberStartRequestDict
from ..models.detector_member_stop_request import DetectorMemberStopRequest, DetectorMemberStopRequestDict
from ..models.detector_publishing_destination_request import (
    DetectorPublishingDestinationRequest,
    DetectorPublishingDestinationRequestDict,
)
from ..models.detector_publishing_destination_request_update_publishing_destination import (
    DetectorPublishingDestinationRequestUpdatePublishingDestination,
    DetectorPublishingDestinationRequestUpdatePublishingDestinationDict,
)
from ..models.detector_request import DetectorRequest, DetectorRequestDict
from ..models.detector_request_update_detector import DetectorRequestUpdateDetector, DetectorRequestUpdateDetectorDict
from ..models.detector_threatintelset_request import DetectorThreatintelsetRequest, DetectorThreatintelsetRequestDict
from ..models.detector_threatintelset_request_update_threat_intel_set import (
    DetectorThreatintelsetRequestUpdateThreatIntelSet,
    DetectorThreatintelsetRequestUpdateThreatIntelSetDict,
)
from ..models.detector_usage_statistics_request import (
    DetectorUsageStatisticsRequest,
    DetectorUsageStatisticsRequestDict,
)
from ..models.disassociate_members_response import DisassociateMembersResponse
from ..models.get_administrator_account_response import GetAdministratorAccountResponse
from ..models.get_coverage_statistics_response import GetCoverageStatisticsResponse
from ..models.get_detector_response import GetDetectorResponse
from ..models.get_filter_response import GetFilterResponse
from ..models.get_findings_response import GetFindingsResponse
from ..models.get_findings_statistics_response import GetFindingsStatisticsResponse
from ..models.get_ip_set_response import GetIpSetResponse
from ..models.get_malware_scan_settings_response import (
    GetMalwareScanSettingsResponse,
    GetMalwareScanSettingsResponseDict,
)
from ..models.get_master_account_response import GetMasterAccountResponse
from ..models.get_member_detectors_response import GetMemberDetectorsResponse
from ..models.get_members_response import GetMembersResponse
from ..models.get_remaining_free_trial_days_response import GetRemainingFreeTrialDaysResponse
from ..models.get_threat_intel_set_response import GetThreatIntelSetResponse
from ..models.get_usage_statistics_response import GetUsageStatisticsResponse
from ..models.invite_members_response import InviteMembersResponse
from ..models.list_coverage_response import ListCoverageResponse
from ..models.list_detectors_response import ListDetectorsResponse
from ..models.list_filters_response import ListFiltersResponse
from ..models.list_findings_response import ListFindingsResponse
from ..models.list_ip_sets_response import ListIpSetsResponse
from ..models.list_members_response import ListMembersResponse
from ..models.list_publishing_destinations_response import ListPublishingDestinationsResponse
from ..models.list_threat_intel_sets_response import ListThreatIntelSetsResponse
from ..models.start_monitoring_members_response import StartMonitoringMembersResponse
from ..models.stop_monitoring_members_response import StopMonitoringMembersResponse
from ..models.update_filter_response import UpdateFilterResponse
from ..models.update_member_detectors_response import UpdateMemberDetectorsResponse
from ..server.server import Server


class Detector:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DetectorWithRawResponse(client, server, auth)

    def accept_administrator_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_administrator_invitation2(
                detector_id, body=body, request_options=request_options
            ),
        )

    def accept_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_invitation(detector_id, body=body, request_options=request_options)
        )

    def archive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.archive_findings(detector_id, body=body, request_options=request_options))

    def create_detector(
        self,
        *,
        body: DetectorRequest | DetectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDetectorResponse:
        """Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start
        using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one
        detector per account per Region. All data sources are enabled in a new detector by default. When you don't
        specify any features, with an exception to RUNTIME_MONITORING, all the optional features are enabled by default.
        When you specify some of the features, any feature that is not specified in the API call gets enabled by
        default, with an exception to RUNTIME_MONITORING. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.create_detector(body=body, request_options=request_options))

    def create_filter(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.create_filter(detector_id, body=body, request_options=request_options))

    def create_ip_set(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIpSetResponse:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.create_ip_set(detector_id, body=body, request_options=request_options))

    def create_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.create_members(detector_id, body=body, request_options=request_options))

    def create_publishing_destination(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePublishingDestinationResponse:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_publishing_destination(
                detector_id, body=body, request_options=request_options
            ),
        )

    def create_sample_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_sample_findings(detector_id, body=body, request_options=request_options)
        )

    def create_threat_intel_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThreatIntelSetResponse:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_threat_intel_set(detector_id, body=body, request_options=request_options)
        )

    def delete_detector(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an Amazon GuardDuty detector that is specified by the detector ID.

        Args:
            detector_id: The unique ID of the detector that you want to delete. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_detector(detector_id, request_options=request_options))

    def delete_filter(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_filter(detector_id, filter_name, request_options=request_options))

    def delete_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_ip_set(detector_id, ip_set_id, request_options=request_options))

    def delete_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.delete_members(detector_id, body=body, request_options=request_options))

    def delete_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_publishing_destination(
                detector_id, destination_id, request_options=request_options
            ),
        )

    def delete_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_threat_intel_set(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    def describe_malware_scans(
        self,
        detector_id: str,
        *,
        body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeMalwareScansResponse:
        """Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An
        administrator can view the malware scans for all the member accounts. There might be regional differences
        because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is
        presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that the request is associated with. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_malware_scans(detector_id, body=body, request_options=request_options)
        )

    def describe_organization_configuration2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_configuration2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def describe_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePublishingDestinationResponse:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_publishing_destination(
                detector_id, destination_id, request_options=request_options
            ),
        )

    def disassociate_from_administrator_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_from_administrator_account2(
                detector_id, request_options=request_options
            ),
        )

    def disassociate_from_master_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_from_master_account(detector_id, request_options=request_options)
        )

    def disassociate_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateMembersResponse:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_members(detector_id, body=body, request_options=request_options)
        )

    def get_administrator_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_administrator_account2(detector_id, request_options=request_options))

    def get_coverage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoverageStatisticsResponse:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_coverage_statistics(detector_id, body=body, request_options=request_options)
        )

    def get_detector(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDetectorResponse:
        """Retrieves a GuardDuty detector specified by the detectorId. There might be regional differences because some
        data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently
        supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that you want to get. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_detector(detector_id, request_options=request_options))

    def get_filter(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFilterResponse:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_filter(detector_id, filter_name, request_options=request_options))

    def get_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_findings(detector_id, body=body, request_options=request_options))

    def get_findings_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_findings_statistics(detector_id, body=body, request_options=request_options)
        )

    def get_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIpSetResponse:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_ip_set(detector_id, ip_set_id, request_options=request_options))

    def get_malware_scan_settings(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMalwareScanSettingsResponse:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_malware_scan_settings(detector_id, request_options=request_options))

    def get_master_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMasterAccountResponse:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_master_account(detector_id, request_options=request_options))

    def get_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMemberDetectorsResponse:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_member_detectors(detector_id, body=body, request_options=request_options)
        )

    def get_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_members(detector_id, body=body, request_options=request_options))

    def get_remaining_free_trial_days(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRemainingFreeTrialDaysResponse:
        """Provides the number of days left for each data source used in the free trial period.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_remaining_free_trial_days(
                detector_id, body=body, request_options=request_options
            ),
        )

    def get_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetThreatIntelSetResponse:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_threat_intel_set(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    def get_usage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_usage_statistics(detector_id, body=body, request_options=request_options)
        )

    def invite_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InviteMembersResponse:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.invite_members(detector_id, body=body, request_options=request_options))

    def list_coverage(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.list_coverage(detector_id, body=body, request_options=request_options))

    def list_detectors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDetectorsResponse:
        """Lists detectorIds of all the existing Amazon GuardDuty detector resources.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_detectors(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_filters(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_filters(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.list_findings(detector_id, body=body, request_options=request_options))

    def list_ip_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIpSetsResponse:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ip_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_members(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_members(
                detector_id,
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    def list_publishing_destinations(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPublishingDestinationsResponse:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_publishing_destinations(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_threat_intel_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThreatIntelSetsResponse:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_threat_intel_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def start_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartMonitoringMembersResponse:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.start_monitoring_members(detector_id, body=body, request_options=request_options)
        )

    def stop_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopMonitoringMembersResponse:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_monitoring_members(detector_id, body=body, request_options=request_options)
        )

    def unarchive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.unarchive_findings(detector_id, body=body, request_options=request_options)
        )

    def update_detector(
        self,
        detector_id: str,
        *,
        body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the GuardDuty detector specified by the detector ID. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector to update. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.update_detector(detector_id, body=body, request_options=request_options))

    def update_filter(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_filter(detector_id, filter_name, body=body, request_options=request_options)
        )

    def update_findings_feedback(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_findings_feedback(detector_id, body=body, request_options=request_options)
        )

    def update_ip_set(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_ip_set(detector_id, ip_set_id, body=body, request_options=request_options)
        )

    def update_malware_scan_settings(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_malware_scan_settings(
                detector_id, body=body, request_options=request_options
            ),
        )

    def update_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMemberDetectorsResponse:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_member_detectors(detector_id, body=body, request_options=request_options)
        )

    def update_organization_configuration2(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_organization_configuration2(
                detector_id, body=body, request_options=request_options
            ),
        )

    def update_publishing_destination(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_publishing_destination(
                detector_id, destination_id, body=body, request_options=request_options
            ),
        )

    def update_threat_intel_set(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_threat_intel_set(
                detector_id, threat_intel_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DetectorWithRawResponse:
        return self._with_raw_response


class AsyncDetector:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDetectorWithRawResponse(client, server, auth)

    async def accept_administrator_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_administrator_invitation2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def accept_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_invitation(detector_id, body=body, request_options=request_options)
        )

    async def archive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.archive_findings(detector_id, body=body, request_options=request_options)
        )

    async def create_detector(
        self,
        *,
        body: DetectorRequest | DetectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDetectorResponse:
        """Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start
        using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one
        detector per account per Region. All data sources are enabled in a new detector by default. When you don't
        specify any features, with an exception to RUNTIME_MONITORING, all the optional features are enabled by default.
        When you specify some of the features, any feature that is not specified in the API call gets enabled by
        default, with an exception to RUNTIME_MONITORING. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.create_detector(body=body, request_options=request_options))

    async def create_filter(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_filter(detector_id, body=body, request_options=request_options)
        )

    async def create_ip_set(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIpSetResponse:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_ip_set(detector_id, body=body, request_options=request_options)
        )

    async def create_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMembersResponse:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_members(detector_id, body=body, request_options=request_options)
        )

    async def create_publishing_destination(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePublishingDestinationResponse:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_publishing_destination(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def create_sample_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_sample_findings(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def create_threat_intel_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThreatIntelSetResponse:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_threat_intel_set(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def delete_detector(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an Amazon GuardDuty detector that is specified by the detector ID.

        Args:
            detector_id: The unique ID of the detector that you want to delete. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.delete_detector(detector_id, request_options=request_options))

    async def delete_filter(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_filter(detector_id, filter_name, request_options=request_options)
        )

    async def delete_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ip_set(detector_id, ip_set_id, request_options=request_options)
        )

    async def delete_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMembersResponse:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_members(detector_id, body=body, request_options=request_options)
        )

    async def delete_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_publishing_destination(
                detector_id, destination_id, request_options=request_options
            ),
        )

    async def delete_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_threat_intel_set(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    async def describe_malware_scans(
        self,
        detector_id: str,
        *,
        body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeMalwareScansResponse:
        """Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An
        administrator can view the malware scans for all the member accounts. There might be regional differences
        because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is
        presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that the request is associated with. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_malware_scans(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def describe_organization_configuration2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeOrganizationConfigurationResponse:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_configuration2(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def describe_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePublishingDestinationResponse:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_publishing_destination(
                detector_id, destination_id, request_options=request_options
            ),
        )

    async def disassociate_from_administrator_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_from_administrator_account2(
                detector_id, request_options=request_options
            ),
        )

    async def disassociate_from_master_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_from_master_account(detector_id, request_options=request_options)
        )

    async def disassociate_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateMembersResponse:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_members(detector_id, body=body, request_options=request_options)
        )

    async def get_administrator_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAdministratorAccountResponse:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_administrator_account2(detector_id, request_options=request_options)
        )

    async def get_coverage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoverageStatisticsResponse:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_coverage_statistics(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_detector(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDetectorResponse:
        """Retrieves a GuardDuty detector specified by the detectorId. There might be regional differences because some
        data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently
        supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that you want to get. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_detector(detector_id, request_options=request_options))

    async def get_filter(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFilterResponse:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_filter(detector_id, filter_name, request_options=request_options)
        )

    async def get_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsResponse:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_findings(detector_id, body=body, request_options=request_options)
        )

    async def get_findings_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsStatisticsResponse:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_findings_statistics(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIpSetResponse:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_ip_set(detector_id, ip_set_id, request_options=request_options))

    async def get_malware_scan_settings(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMalwareScanSettingsResponse:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_malware_scan_settings(detector_id, request_options=request_options)
        )

    async def get_master_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMasterAccountResponse:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_master_account(detector_id, request_options=request_options))

    async def get_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMemberDetectorsResponse:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_member_detectors(detector_id, body=body, request_options=request_options)
        )

    async def get_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMembersResponse:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_members(detector_id, body=body, request_options=request_options)
        )

    async def get_remaining_free_trial_days(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRemainingFreeTrialDaysResponse:
        """Provides the number of days left for each data source used in the free trial period.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_remaining_free_trial_days(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def get_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetThreatIntelSetResponse:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_threat_intel_set(
                detector_id, threat_intel_set_id, request_options=request_options
            ),
        )

    async def get_usage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUsageStatisticsResponse:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_usage_statistics(detector_id, body=body, request_options=request_options)
        )

    async def invite_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InviteMembersResponse:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.invite_members(detector_id, body=body, request_options=request_options)
        )

    async def list_coverage(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_coverage(detector_id, body=body, request_options=request_options)
        )

    async def list_detectors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDetectorsResponse:
        """Lists detectorIds of all the existing Amazon GuardDuty detector resources.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_detectors(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_filters(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_filters(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_findings(detector_id, body=body, request_options=request_options)
        )

    async def list_ip_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIpSetsResponse:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ip_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_members(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_members(
                detector_id,
                max_results=max_results,
                next_token=next_token,
                only_associated=only_associated,
                request_options=request_options,
            ),
        )

    async def list_publishing_destinations(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPublishingDestinationsResponse:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_publishing_destinations(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_threat_intel_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThreatIntelSetsResponse:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_threat_intel_sets(
                detector_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def start_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartMonitoringMembersResponse:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_monitoring_members(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def stop_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopMonitoringMembersResponse:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_monitoring_members(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def unarchive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.unarchive_findings(detector_id, body=body, request_options=request_options)
        )

    async def update_detector(
        self,
        detector_id: str,
        *,
        body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the GuardDuty detector specified by the detector ID. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector to update. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_detector(detector_id, body=body, request_options=request_options)
        )

    async def update_filter(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_filter(
                detector_id, filter_name, body=body, request_options=request_options
            ),
        )

    async def update_findings_feedback(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_findings_feedback(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def update_ip_set(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_ip_set(
                detector_id, ip_set_id, body=body, request_options=request_options
            ),
        )

    async def update_malware_scan_settings(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_malware_scan_settings(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def update_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMemberDetectorsResponse:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_member_detectors(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def update_organization_configuration2(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_organization_configuration2(
                detector_id, body=body, request_options=request_options
            ),
        )

    async def update_publishing_destination(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_publishing_destination(
                detector_id, destination_id, body=body, request_options=request_options
            ),
        )

    async def update_threat_intel_set(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerErrorException ``error`` is
                ``BadRequestException | AccessDeniedException | InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_threat_intel_set(
                detector_id, threat_intel_set_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDetectorWithRawResponse:
        return self._with_raw_response


class DetectorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_administrator_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptAdministratorInvitation2ErrorBody]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdministratorRequest | DetectorAdministratorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=accept_administrator_invitation2_error_mapper,
            request_options=request_options,
        )

    def accept_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMasterRequest | DetectorMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    def archive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArchiveFindingsErrorBody]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/archive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=archive_findings_error_mapper,
            request_options=request_options,
        )

    def create_detector(
        self,
        *,
        body: DetectorRequest | DetectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDetectorResponse, CreateDetectorErrorBody]:
        """Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start
        using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one
        detector per account per Region. All data sources are enabled in a new detector by default. When you don't
        specify any features, with an exception to RUNTIME_MONITORING, all the optional features are enabled by default.
        When you specify some of the features, any feature that is not specified in the API call gets enabled by
        default, with an exception to RUNTIME_MONITORING. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorRequest | DetectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDetectorResponse],
            error_mapper=create_detector_error_mapper,
            request_options=request_options,
        )

    def create_filter(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequest | DetectorFilterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFilterResponse],
            error_mapper=create_filter_error_mapper,
            request_options=request_options,
        )

    def create_ip_set(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIpSetResponse, CreateIpSetErrorBody]:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequest | DetectorIpsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIpSetResponse],
            error_mapper=create_ip_set_error_mapper,
            request_options=request_options,
        )

    def create_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberRequest | DetectorMemberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMembersResponse],
            error_mapper=create_members_error_mapper,
            request_options=request_options,
        )

    def create_publishing_destination(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestinationErrorBody]:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePublishingDestinationResponse],
            error_mapper=create_publishing_destination_error_mapper,
            request_options=request_options,
        )

    def create_sample_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/create"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings_error_mapper,
            request_options=request_options,
        )

    def create_threat_intel_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSetErrorBody]:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThreatIntelSetResponse],
            error_mapper=create_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    def delete_detector(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDetectorErrorBody]:
        """Deletes an Amazon GuardDuty detector that is specified by the detector ID.

        Args:
            detector_id: The unique ID of the detector that you want to delete. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_detector_error_mapper,
            request_options=request_options,
        )

    def delete_filter(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFilterErrorBody]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_filter_error_mapper,
            request_options=request_options,
        )

    def delete_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteIpSetErrorBody]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ip_set_error_mapper,
            request_options=request_options,
        )

    def delete_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/delete"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMembersResponse],
            error_mapper=delete_members_error_mapper,
            request_options=request_options,
        )

    def delete_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePublishingDestinationErrorBody]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_publishing_destination_error_mapper,
            request_options=request_options,
        )

    def delete_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatIntelSetErrorBody]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    def describe_malware_scans(
        self,
        detector_id: str,
        *,
        body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMalwareScansResponse, DescribeMalwareScansErrorBody]:
        """Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An
        administrator can view the malware scans for all the member accounts. There might be regional differences
        because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is
        presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that the request is associated with. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scans"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMalwareScansResponse],
            error_mapper=describe_malware_scans_error_mapper,
            request_options=request_options,
        )

    def describe_organization_configuration2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfiguration2ErrorBody]:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration2_error_mapper,
            request_options=request_options,
        )

    def describe_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestinationErrorBody]:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePublishingDestinationResponse],
            error_mapper=describe_publishing_destination_error_mapper,
            request_options=request_options,
        )

    def disassociate_from_administrator_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccount2ErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account2_error_mapper,
            request_options=request_options,
        )

    def disassociate_from_master_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account_error_mapper,
            request_options=request_options,
        )

    def disassociate_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMembersResponse, DisassociateMembersErrorBody]:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateMembersResponse],
            error_mapper=disassociate_members_error_mapper,
            request_options=request_options,
        )

    def get_administrator_account2(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccount2ErrorBody]:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account2_error_mapper,
            request_options=request_options,
        )

    def get_coverage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatisticsErrorBody]:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoverageStatisticsResponse],
            error_mapper=get_coverage_statistics_error_mapper,
            request_options=request_options,
        )

    def get_detector(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDetectorResponse, GetDetectorErrorBody]:
        """Retrieves a GuardDuty detector specified by the detectorId. There might be regional differences because some
        data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently
        supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that you want to get. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDetectorResponse],
            error_mapper=get_detector_error_mapper,
            request_options=request_options,
        )

    def get_filter(
        self, detector_id: str, filter_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFilterResponse, GetFilterErrorBody]:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFilterResponse],
            error_mapper=get_filter_error_mapper,
            request_options=request_options,
        )

    def get_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsResponse],
            error_mapper=get_findings_error_mapper,
            request_options=request_options,
        )

    def get_findings_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics_error_mapper,
            request_options=request_options,
        )

    def get_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIpSetResponse, GetIpSetErrorBody]:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIpSetResponse],
            error_mapper=get_ip_set_error_mapper,
            request_options=request_options,
        )

    def get_malware_scan_settings(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettingsErrorBody]:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMalwareScanSettingsResponse],
            error_mapper=get_malware_scan_settings_error_mapper,
            request_options=request_options,
        )

    def get_master_account(
        self, detector_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account_error_mapper,
            request_options=request_options,
        )

    def get_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectorsErrorBody]:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemberDetectorsResponse],
            error_mapper=get_member_detectors_error_mapper,
            request_options=request_options,
        )

    def get_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembersErrorBody]:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberGetRequest | DetectorMemberGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMembersResponse],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    def get_remaining_free_trial_days(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDaysErrorBody]:
        """Provides the number of days left for each data source used in the free trial period.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/freeTrial/daysRemaining"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRemainingFreeTrialDaysResponse],
            error_mapper=get_remaining_free_trial_days_error_mapper,
            request_options=request_options,
        )

    def get_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSetErrorBody]:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThreatIntelSetResponse],
            error_mapper=get_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    def get_usage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/usage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics_error_mapper,
            request_options=request_options,
        )

    def invite_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InviteMembersResponse, InviteMembersErrorBody]:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/invite"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InviteMembersResponse],
            error_mapper=invite_members_error_mapper,
            request_options=request_options,
        )

    def list_coverage(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageRequest | DetectorCoverageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoverageResponse],
            error_mapper=list_coverage_error_mapper,
            request_options=request_options,
        )

    def list_detectors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectorsResponse, ListDetectorsErrorBody]:
        """Lists detectorIds of all the existing Amazon GuardDuty detector resources.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDetectorsResponse],
            error_mapper=list_detectors_error_mapper,
            request_options=request_options,
        )

    def list_filters(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFiltersResponse],
            error_mapper=list_filters_error_mapper,
            request_options=request_options,
        )

    def list_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsRequest | DetectorFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )

    def list_ip_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIpSetsResponse, ListIpSetsErrorBody]:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIpSetsResponse],
            error_mapper=list_ip_sets_error_mapper,
            request_options=request_options,
        )

    def list_members(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    def list_publishing_destinations(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinationsErrorBody]:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPublishingDestinationsResponse],
            error_mapper=list_publishing_destinations_error_mapper,
            request_options=request_options,
        )

    def list_threat_intel_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSetsErrorBody]:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThreatIntelSetsResponse],
            error_mapper=list_threat_intel_sets_error_mapper,
            request_options=request_options,
        )

    def start_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembersErrorBody]:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/start"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStartRequest | DetectorMemberStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMonitoringMembersResponse],
            error_mapper=start_monitoring_members_error_mapper,
            request_options=request_options,
        )

    def stop_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembersErrorBody]:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/stop"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStopRequest | DetectorMemberStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopMonitoringMembersResponse],
            error_mapper=stop_monitoring_members_error_mapper,
            request_options=request_options,
        )

    def unarchive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnarchiveFindingsErrorBody]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/unarchive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=unarchive_findings_error_mapper,
            request_options=request_options,
        )

    def update_detector(
        self,
        detector_id: str,
        *,
        body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDetectorErrorBody]:
        """Updates the GuardDuty detector specified by the detector ID. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector to update. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_detector_error_mapper,
            request_options=request_options,
        )

    def update_filter(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFilterResponse],
            error_mapper=update_filter_error_mapper,
            request_options=request_options,
        )

    def update_findings_feedback(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFindingsFeedbackErrorBody]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/feedback"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_findings_feedback_error_mapper,
            request_options=request_options,
        )

    def update_ip_set(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIpSetErrorBody]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_ip_set_error_mapper,
            request_options=request_options,
        )

    def update_malware_scan_settings(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMalwareScanSettingsErrorBody]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_malware_scan_settings_error_mapper,
            request_options=request_options,
        )

    def update_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectorsErrorBody]:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/update"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMemberDetectorsResponse],
            error_mapper=update_member_detectors_error_mapper,
            request_options=request_options,
        )

    def update_organization_configuration2(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfiguration2ErrorBody]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdminRequest | DetectorAdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration2_error_mapper,
            request_options=request_options,
        )

    def update_publishing_destination(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePublishingDestinationErrorBody]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorPublishingDestinationRequestUpdatePublishingDestination
                    | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_publishing_destination_error_mapper,
            request_options=request_options,
        )

    def update_threat_intel_set(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatIntelSetErrorBody]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatintelsetRequestUpdateThreatIntelSet
                    | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_threat_intel_set_error_mapper,
            request_options=request_options,
        )


class AsyncDetectorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_administrator_invitation2(
        self,
        detector_id: str,
        *,
        body: DetectorAdministratorRequest | DetectorAdministratorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptAdministratorInvitation2ErrorBody]:
        """Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that
        sent the invitation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdministratorRequest | DetectorAdministratorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=accept_administrator_invitation2_error_mapper,
            request_options=request_options,
        )

    async def accept_invitation(
        self,
        detector_id: str,
        *,
        body: DetectorMasterRequest | DetectorMasterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AcceptInvitationErrorBody]:
        """Accepts the invitation to be monitored by a GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMasterRequest | DetectorMasterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=accept_invitation_error_mapper,
            request_options=request_options,
        )

    async def archive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArchiveFindingsErrorBody]:
        """Archives GuardDuty findings that are specified by the list of finding IDs. Only the administrator account can
        archive findings. Member accounts don't have permission to archive findings from their accounts.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to archive.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/archive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsArchiveRequest | DetectorFindingsArchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=archive_findings_error_mapper,
            request_options=request_options,
        )

    async def create_detector(
        self,
        *,
        body: DetectorRequest | DetectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDetectorResponse, CreateDetectorErrorBody]:
        """Creates a single GuardDuty detector. A detector is a resource that represents the GuardDuty service. To start
        using GuardDuty, you must create a detector in each Region where you enable the service. You can have only one
        detector per account per Region. All data sources are enabled in a new detector by default. When you don't
        specify any features, with an exception to RUNTIME_MONITORING, all the optional features are enabled by default.
        When you specify some of the features, any feature that is not specified in the API call gets enabled by
        default, with an exception to RUNTIME_MONITORING. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorRequest | DetectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDetectorResponse],
            error_mapper=create_detector_error_mapper,
            request_options=request_options,
        )

    async def create_filter(
        self,
        detector_id: str,
        *,
        body: DetectorFilterRequest | DetectorFilterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]:
        """Creates a filter using the specified finding criteria. The maximum number of saved filters per Amazon Web
        Services account per Region is 100. For more information, see Quotas for GuardDuty.

        Args:
            detector_id: The detector ID associated with the GuardDuty account for which you want to create a filter. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequest | DetectorFilterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFilterResponse],
            error_mapper=create_filter_error_mapper,
            request_options=request_options,
        )

    async def create_ip_set(
        self,
        detector_id: str,
        *,
        body: DetectorIpsetRequest | DetectorIpsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIpSetResponse, CreateIpSetErrorBody]:
        """Creates a new IPSet, which is called a trusted IP list in the console user interface. An IPSet is a list of
        IP addresses that are trusted for secure communication with Amazon Web Services infrastructure and applications.
        GuardDuty doesn't generate findings for IP addresses that are included in IPSets. Only users from the
        administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create an IPSet.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequest | DetectorIpsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIpSetResponse],
            error_mapper=create_ip_set_error_mapper,
            request_options=request_options,
        )

    async def create_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberRequest | DetectorMemberRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMembersResponse, CreateMembersErrorBody]:
        """Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web
        Services account IDs. This step is a prerequisite for managing the associated member accounts either by
        invitation or through an organization. As a delegated administrator, using CreateMembers will enable GuardDuty
        in the added member accounts, with the exception of the organization delegated administrator account. A
        delegated administrator must enable GuardDuty prior to being added as a member. When you use CreateMembers as an
        Organizations delegated administrator, GuardDuty applies your organization's auto-enable settings to the member
        accounts in this request, irrespective of the accounts being new or existing members. For more information about
        the existing auto-enable settings for your organization, see DescribeOrganizationConfiguration. If you
        disassociate a member account that was added by invitation, the member account details obtained from this API,
        including the associated email addresses, will be retained. This is done so that the delegated administrator can
        invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove the details
        associa

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to associate member
                accounts. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberRequest | DetectorMemberRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMembersResponse],
            error_mapper=create_members_error_mapper,
            request_options=request_options,
        )

    async def create_publishing_destination(
        self,
        detector_id: str,
        *,
        body: DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePublishingDestinationResponse, CreatePublishingDestinationErrorBody]:
        """Creates a publishing destination where you can export your GuardDuty findings. Before you start exporting the
        findings, the destination resource must exist.

        Args:
            detector_id: The ID of the GuardDuty detector associated with the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorPublishingDestinationRequest | DetectorPublishingDestinationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePublishingDestinationResponse],
            error_mapper=create_publishing_destination_error_mapper,
            request_options=request_options,
        )

    async def create_sample_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSampleFindingsErrorBody]:
        """Generates sample findings of types specified by the list of finding types. If 'NULL' is specified for
        findingTypes, the API generates sample findings of all supported finding types.

        Args:
            detector_id: The ID of the detector for which you need to create sample findings. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/create"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsCreateRequest | DetectorFindingsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_sample_findings_error_mapper,
            request_options=request_options,
        )

    async def create_threat_intel_set(
        self,
        detector_id: str,
        *,
        body: DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThreatIntelSetResponse, CreateThreatIntelSetErrorBody]:
        """Creates a new ThreatIntelSet. ThreatIntelSets consist of known malicious IP addresses. GuardDuty generates
        findings based on ThreatIntelSets. Only users of the administrator account can use this operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account for which you want to create a
                threatIntelSet. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorThreatintelsetRequest | DetectorThreatintelsetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThreatIntelSetResponse],
            error_mapper=create_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    async def delete_detector(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDetectorErrorBody]:
        """Deletes an Amazon GuardDuty detector that is specified by the detector ID.

        Args:
            detector_id: The unique ID of the detector that you want to delete. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_detector_error_mapper,
            request_options=request_options,
        )

    async def delete_filter(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFilterErrorBody]:
        """Deletes the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_filter_error_mapper,
            request_options=request_options,
        )

    async def delete_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteIpSetErrorBody]:
        """Deletes the IPSet specified by the ipSetId. IPSets are called trusted IP lists in the console user interface.

        Args:
            detector_id: The unique ID of the detector associated with the IPSet. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ip_set_error_mapper,
            request_options=request_options,
        )

    async def delete_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMembersResponse, DeleteMembersErrorBody]:
        """Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account
        IDs. With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error
        if you attempt to disable GuardDuty for a member account in your organization.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to delete. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/delete"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDeleteRequest | DetectorMemberDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMembersResponse],
            error_mapper=delete_members_error_mapper,
            request_options=request_options,
        )

    async def delete_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeletePublishingDestinationErrorBody]:
        """Deletes the publishing definition with the specified destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to delete. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_publishing_destination_error_mapper,
            request_options=request_options,
        )

    async def delete_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteThreatIntelSetErrorBody]:
        """Deletes the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    async def describe_malware_scans(
        self,
        detector_id: str,
        *,
        body: DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMalwareScansResponse, DescribeMalwareScansErrorBody]:
        """Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An
        administrator can view the malware scans for all the member accounts. There might be regional differences
        because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is
        presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that the request is associated with. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scans"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMalwareScansRequest | DetectorMalwareScansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMalwareScansResponse],
            error_mapper=describe_malware_scans_error_mapper,
            request_options=request_options,
        )

    async def describe_organization_configuration2(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfiguration2ErrorBody]:
        """Returns information about the account selected as the delegated administrator for GuardDuty. There might be
        regional differences because some data sources might not be available in all the Amazon Web Services Regions
        where GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the delegated administrator for which you need to retrieve the information.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration2_error_mapper,
            request_options=request_options,
        )

    async def describe_publishing_destination(
        self, detector_id: str, destination_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePublishingDestinationResponse, DescribePublishingDestinationErrorBody]:
        """Returns information about the publishing destination specified by the provided destinationId.

        Args:
            detector_id: The unique ID of the detector associated with the publishing destination to retrieve. To find
                the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePublishingDestinationResponse],
            error_mapper=describe_publishing_destination_error_mapper,
            request_options=request_options,
        )

    async def disassociate_from_administrator_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromAdministratorAccount2ErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.
        With autoEnableOrganizationMembers configuration for your organization set to ALL, you'll receive an error if
        you attempt to disable GuardDuty in a member account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/administrator/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_administrator_account2_error_mapper,
            request_options=request_options,
        )

    async def disassociate_from_master_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateFromMasterAccountErrorBody]:
        """Disassociates the current GuardDuty member account from its administrator account. When you disassociate an
        invited member from a GuardDuty delegated administrator, the member account details obtained from the
        CreateMembers API, including the associated email addresses, are retained. This is done so that the delegated
        administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again. To remove
        the details associated with a member account, the delegated administrator must invoke the DeleteMembers API.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/master/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_from_master_account_error_mapper,
            request_options=request_options,
        )

    async def disassociate_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMembersResponse, DisassociateMembersErrorBody]:
        """Disassociates GuardDuty member accounts (from the current administrator account) specified by the account
        IDs. When you disassociate an invited member from a GuardDuty delegated administrator, the member account
        details obtained from the CreateMembers API, including the associated email addresses, are retained. This is
        done so that the delegated administrator can invoke the InviteMembers API without the need to invoke the
        CreateMembers API again. To remove the details associated with a member account, the delegated administrator
        must invoke the DeleteMembers API. With autoEnableOrganizationMembers configuration for your organization set to
        ALL, you'll receive an error if you attempt to disassociate a member account before removing them from your
        organization. If you disassociate a member account that was added by invitation, the member account details
        obtained from this API, including the associated email addresses, will be retained. This is done so that the
        delegated administrator can invoke the InviteMembers API without the need to invoke the CreateMembers API again.
        To remove the details associated with a member account, the delegated administrator must invoke the
        DeleteMembers

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to disassociate
                from the administrator account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/disassociate"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDisassociateRequest | DetectorMemberDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateMembersResponse],
            error_mapper=disassociate_members_error_mapper,
            request_options=request_options,
        )

    async def get_administrator_account2(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAdministratorAccountResponse, GetAdministratorAccount2ErrorBody]:
        """Provides the details of the GuardDuty administrator account associated with the current GuardDuty member
        account. Based on the type of account that runs this API, the following list shows how the API behavior varies:
        When the GuardDuty administrator account runs this API, it will return success (HTTP 200) but no content. When a
        member account runs this API, it will return the details of the GuardDuty administrator account that is
        associated with this calling member account. When an individual account (not associated with an organization)
        runs this API, it will return success (HTTP 200) but no content.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/administrator"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAdministratorAccountResponse],
            error_mapper=get_administrator_account2_error_mapper,
            request_options=request_options,
        )

    async def get_coverage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoverageStatisticsResponse, GetCoverageStatisticsErrorBody]:
        """Retrieves aggregated statistics for your account. If you are a GuardDuty administrator, you can retrieve the
        statistics for all the resources associated with the active member accounts in your organization who have
        enabled Runtime Monitoring and have the GuardDuty security agent running on their resources.

        Args:
            detector_id: The unique ID of the GuardDuty detector. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageStatisticsRequest | DetectorCoverageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoverageStatisticsResponse],
            error_mapper=get_coverage_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_detector(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDetectorResponse, GetDetectorErrorBody]:
        """Retrieves a GuardDuty detector specified by the detectorId. There might be regional differences because some
        data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently
        supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that you want to get. To find the detectorId in the current
                Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDetectorResponse],
            error_mapper=get_detector_error_mapper,
            request_options=request_options,
        )

    async def get_filter(
        self, detector_id: str, filter_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFilterResponse, GetFilterErrorBody]:
        """Returns the details of the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that is associated with this filter. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            filter_name: The name of the filter you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFilterResponse],
            error_mapper=get_filter_error_mapper,
            request_options=request_options,
        )

    async def get_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsResponse, GetFindingsErrorBody]:
        """Describes Amazon GuardDuty findings specified by finding IDs.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsGetRequest | DetectorFindingsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsResponse],
            error_mapper=get_findings_error_mapper,
            request_options=request_options,
        )

    async def get_findings_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsStatisticsResponse, GetFindingsStatisticsErrorBody]:
        """Lists GuardDuty findings statistics for the specified detector ID. You must provide either
        findingStatisticTypes or groupBy parameter, and not both. You can use the maxResults and orderBy parameters only
        when using groupBy. There might be regional differences because some flags might not be available in all the
        Regions where GuardDuty is currently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector whose findings statistics you want to retrieve. To find the detectorId
                in the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsStatisticsRequest | DetectorFindingsStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsStatisticsResponse],
            error_mapper=get_findings_statistics_error_mapper,
            request_options=request_options,
        )

    async def get_ip_set(
        self, detector_id: str, ip_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIpSetResponse, GetIpSetErrorBody]:
        """Retrieves the IPSet specified by the ipSetId.

        Args:
            detector_id: The unique ID of the detector that is associated with the IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            ip_set_id: The unique ID of the IPSet to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIpSetResponse],
            error_mapper=get_ip_set_error_mapper,
            request_options=request_options,
        )

    async def get_malware_scan_settings(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMalwareScanSettingsResponse, GetMalwareScanSettingsErrorBody]:
        """Returns the details of the malware scan settings. There might be regional differences because some data
        sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported.
        For more information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that is associated with this scan. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMalwareScanSettingsResponse],
            error_mapper=get_malware_scan_settings_error_mapper,
            request_options=request_options,
        )

    async def get_master_account(
        self, detector_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMasterAccountResponse, GetMasterAccountErrorBody]:
        """Provides the details for the GuardDuty administrator account associated with the current GuardDuty member
        account.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/master"),
            path_params=[param[str]("DetectorId", detector_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMasterAccountResponse],
            error_mapper=get_master_account_error_mapper,
            request_options=request_options,
        )

    async def get_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberDetectorsResponse, GetMemberDetectorsErrorBody]:
        """Describes which data sources are enabled for the member account's detector. There might be regional
        differences because some data sources might not be available in all the Amazon Web Services Regions where
        GuardDuty is presently supported. For more information, see Regions and endpoints.

        Args:
            detector_id: The detector ID for the administrator account. To find the detectorId in the current Region,
                see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorGetRequest | DetectorMemberDetectorGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemberDetectorsResponse],
            error_mapper=get_member_detectors_error_mapper,
            request_options=request_options,
        )

    async def get_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberGetRequest | DetectorMemberGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMembersResponse, GetMembersErrorBody]:
        """Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account
        IDs.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account whose members you want to retrieve. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/get"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberGetRequest | DetectorMemberGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMembersResponse],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    async def get_remaining_free_trial_days(
        self,
        detector_id: str,
        *,
        body: DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRemainingFreeTrialDaysResponse, GetRemainingFreeTrialDaysErrorBody]:
        """Provides the number of days left for each data source used in the free trial period.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty member account. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/freeTrial/daysRemaining"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFreeTrialDaysRemainingRequest | DetectorFreeTrialDaysRemainingRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRemainingFreeTrialDaysResponse],
            error_mapper=get_remaining_free_trial_days_error_mapper,
            request_options=request_options,
        )

    async def get_threat_intel_set(
        self, detector_id: str, threat_intel_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetThreatIntelSetResponse, GetThreatIntelSetErrorBody]:
        """Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID of the threatIntelSet that you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThreatIntelSetResponse],
            error_mapper=get_threat_intel_set_error_mapper,
            request_options=request_options,
        )

    async def get_usage_statistics(
        self,
        detector_id: str,
        *,
        body: DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUsageStatisticsResponse, GetUsageStatisticsErrorBody]:
        """Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly
        enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may
        differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost
        estimate. For more information, see Understanding How Usage Costs are Calculated.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose usage statistics you want to
                retrieve. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/usage/statistics"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorUsageStatisticsRequest | DetectorUsageStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUsageStatisticsResponse],
            error_mapper=get_usage_statistics_error_mapper,
            request_options=request_options,
        )

    async def invite_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InviteMembersResponse, InviteMembersErrorBody]:
        """Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web
        Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your
        GuardDuty environment, this step is not needed. For more information, see Managing accounts with organizations.
        To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the
        potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can
        either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account
        can choose to accept the invitation from only one Amazon Web Services account. For more information, see
        Managing GuardDuty accounts by invitation. After the invite has been accepted and you choose to disassociate a
        member account (by using DisassociateMembers) from your account, the details of the member account obtained by
        invoking CreateMembers, including the associated email addresses, will be retained. This is done so that you can
        invoke InviteMembers without the need to invoke CreateMembers again. To remove the details associated with

        Args:
            detector_id: The unique ID of the detector of the GuardDuty account with which you want to invite members.
                To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/invite"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberInviteRequest | DetectorMemberInviteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InviteMembersResponse],
            error_mapper=invite_members_error_mapper,
            request_options=request_options,
        )

    async def list_coverage(
        self,
        detector_id: str,
        *,
        body: DetectorCoverageRequest | DetectorCoverageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]:
        """Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all
        resources associated with the active member accounts in your organization. Make sure the accounts have Runtime
        Monitoring enabled and GuardDuty agent running on their resources.

        Args:
            detector_id: The unique ID of the detector whose coverage details you want to retrieve. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/coverage"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorCoverageRequest | DetectorCoverageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoverageResponse],
            error_mapper=list_coverage_error_mapper,
            request_options=request_options,
        )

    async def list_detectors(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectorsResponse, ListDetectorsErrorBody]:
        """Lists detectorIds of all the existing Amazon GuardDuty detector resources.

        Args:
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDetectorsResponse],
            error_mapper=list_detectors_error_mapper,
            request_options=request_options,
        )

    async def list_filters(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]:
        """Returns a paginated list of the current filters.

        Args:
            detector_id: The unique ID of the detector that is associated with the filter. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/filter"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFiltersResponse],
            error_mapper=list_filters_error_mapper,
            request_options=request_options,
        )

    async def list_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsRequest | DetectorFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Lists GuardDuty findings for the specified detector ID. There might be regional differences because some
        flags might not be available in all the Regions where GuardDuty is currently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that specifies the GuardDuty service whose findings you want to list. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsRequest | DetectorFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )

    async def list_ip_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIpSetsResponse, ListIpSetsErrorBody]:
        """Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a
        member account, the IPSets returned are the IPSets from the associated administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with IPSet. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/ipset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIpSetsResponse],
            error_mapper=list_ip_sets_error_mapper,
            request_options=request_options,
        )

    async def list_members(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        only_associated: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """Lists details about all member accounts for the current GuardDuty administrator account.

        Args:
            detector_id: The unique ID of the detector that is associated with the member. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items you want in the response.
                The default value is 50. The maximum value is 50.
            next_token: You can use this parameter when paginating results. Set the value of this parameter to null on
                your first call to the list action. For subsequent calls to the action, fill nextToken in the request
                with the value of NextToken from the previous response to continue listing data.
            only_associated: Specifies whether to only return associated members or to return all members (including
                members who haven't been invited yet or have been disassociated). Member accounts must have been
                previously associated with the GuardDuty administrator account using Create Members .
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/member"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("onlyAssociated", only_associated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )

    async def list_publishing_destinations(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublishingDestinationsResponse, ListPublishingDestinationsErrorBody]:
        """Returns a list of publishing destinations associated with the specified detectorId.

        Args:
            detector_id: The detector ID for which you want to retrieve the publishing destination. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: The maximum number of results to return in the response.
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPublishingDestinationsResponse],
            error_mapper=list_publishing_destinations_error_mapper,
            request_options=request_options,
        )

    async def list_threat_intel_sets(
        self,
        detector_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThreatIntelSetsResponse, ListThreatIntelSetsErrorBody]:
        """Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation
        from a member account, the ThreatIntelSets associated with the administrator account are returned.

        Args:
            detector_id: The unique ID of the detector that is associated with the threatIntelSet. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            max_results: You can use this parameter to indicate the maximum number of items that you want in the
                response. The default value is 50. The maximum value is 50.
            next_token: You can use this parameter to paginate results in the response. Set the value of this parameter
                to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the
                request with the value of NextToken from the previous response to continue listing data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset"),
            path_params=[param[str]("DetectorId", detector_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThreatIntelSetsResponse],
            error_mapper=list_threat_intel_sets_error_mapper,
            request_options=request_options,
        )

    async def start_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStartRequest | DetectorMemberStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMonitoringMembersResponse, StartMonitoringMembersErrorBody]:
        """Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of
        accounts that you stopped monitoring with the StopMonitoringMembers operation.

        Args:
            detector_id: The unique ID of the detector of the GuardDuty administrator account associated with the member
                accounts to monitor. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/start"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStartRequest | DetectorMemberStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMonitoringMembersResponse],
            error_mapper=start_monitoring_members_error_mapper,
            request_options=request_options,
        )

    async def stop_monitoring_members(
        self,
        detector_id: str,
        *,
        body: DetectorMemberStopRequest | DetectorMemberStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopMonitoringMembersResponse, StopMonitoringMembersErrorBody]:
        """Stops GuardDuty monitoring for the specified member accounts. Use the StartMonitoringMembers operation to
        restart monitoring for those accounts. With autoEnableOrganizationMembers configuration for your organization
        set to ALL, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.

        Args:
            detector_id: The unique ID of the detector associated with the GuardDuty administrator account that is
                monitoring member accounts. To find the detectorId in the current Region, see the Settings page in the
                GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/stop"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberStopRequest | DetectorMemberStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopMonitoringMembersResponse],
            error_mapper=stop_monitoring_members_error_mapper,
            request_options=request_options,
        )

    async def unarchive_findings(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnarchiveFindingsErrorBody]:
        """Unarchives GuardDuty findings specified by the findingIds.

        Args:
            detector_id: The ID of the detector associated with the findings to unarchive. To find the detectorId in the
                current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/unarchive"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsUnarchiveRequest | DetectorFindingsUnarchiveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=unarchive_findings_error_mapper,
            request_options=request_options,
        )

    async def update_detector(
        self,
        detector_id: str,
        *,
        body: DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDetectorErrorBody]:
        """Updates the GuardDuty detector specified by the detector ID. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector to update. To find the detectorId in the current Region, see the
                Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorRequestUpdateDetector | DetectorRequestUpdateDetectorDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_detector_error_mapper,
            request_options=request_options,
        )

    async def update_filter(
        self,
        detector_id: str,
        filter_name: str,
        *,
        body: DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]:
        """Updates the filter specified by the filter name.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update a
                filter. To find the detectorId in the current Region, see the Settings page in the GuardDuty console, or
                run the ListDetectors API.
            filter_name: The name of the filter.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/filter/{FilterName}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("FilterName", filter_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFilterRequestUpdateFilter | DetectorFilterRequestUpdateFilterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFilterResponse],
            error_mapper=update_filter_error_mapper,
            request_options=request_options,
        )

    async def update_findings_feedback(
        self,
        detector_id: str,
        *,
        body: DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFindingsFeedbackErrorBody]:
        """Marks the specified GuardDuty findings as useful or not useful.

        Args:
            detector_id: The ID of the detector that is associated with the findings for which you want to update the
                feedback. To find the detectorId in the current Region, see the Settings page in the GuardDuty console,
                or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/findings/feedback"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorFindingsFeedbackRequest | DetectorFindingsFeedbackRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_findings_feedback_error_mapper,
            request_options=request_options,
        )

    async def update_ip_set(
        self,
        detector_id: str,
        ip_set_id: str,
        *,
        body: DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIpSetErrorBody]:
        """Updates the IPSet specified by the IPSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose IPSet you want to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            ip_set_id: The unique ID that specifies the IPSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/ipset/{IpSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("IpSetId", ip_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorIpsetRequestUpdateIpSet | DetectorIpsetRequestUpdateIpSetDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_ip_set_error_mapper,
            request_options=request_options,
        )

    async def update_malware_scan_settings(
        self,
        detector_id: str,
        *,
        body: GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMalwareScanSettingsErrorBody]:
        """Updates the malware scan settings. There might be regional differences because some data sources might not be
        available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information,
        see Regions and endpoints.

        Args:
            detector_id: The unique ID of the detector that specifies the GuardDuty service where you want to update
                scan settings. To find the detectorId in the current Region, see the Settings page in the GuardDuty
                console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/malware-scan-settings"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetMalwareScanSettingsResponse | GetMalwareScanSettingsResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_malware_scan_settings_error_mapper,
            request_options=request_options,
        )

    async def update_member_detectors(
        self,
        detector_id: str,
        *,
        body: DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemberDetectorsResponse, UpdateMemberDetectorsErrorBody]:
        """Contains information on member accounts to be updated. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The detector ID of the administrator account. To find the detectorId in the current Region, see
                the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/member/detector/update"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorMemberDetectorUpdateRequest | DetectorMemberDetectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMemberDetectorsResponse],
            error_mapper=update_member_detectors_error_mapper,
            request_options=request_options,
        )

    async def update_organization_configuration2(
        self,
        detector_id: str,
        *,
        body: DetectorAdminRequest | DetectorAdminRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrganizationConfiguration2ErrorBody]:
        """Configures the delegated administrator account with the provided values. You must provide a value for either
        autoEnableOrganizationMembers or autoEnable, but not both. Specifying both EKS Runtime Monitoring
        (EKS_RUNTIME_MONITORING) and Runtime Monitoring (RUNTIME_MONITORING) will cause an error. You can add only one
        of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources.
        For more information, see Runtime Monitoring. There might be regional differences because some data sources
        might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more
        information, see Regions and endpoints.

        Args:
            detector_id: The ID of the detector that configures the delegated administrator. To find the detectorId in
                the current Region, see the Settings page in the GuardDuty console, or run the ListDetectors API.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/admin"),
            path_params=[param[str]("DetectorId", detector_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectorAdminRequest | DetectorAdminRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_organization_configuration2_error_mapper,
            request_options=request_options,
        )

    async def update_publishing_destination(
        self,
        detector_id: str,
        destination_id: str,
        *,
        body: (
            DetectorPublishingDestinationRequestUpdatePublishingDestination
            | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdatePublishingDestinationErrorBody]:
        """Updates information about the publishing destination specified by the destinationId.

        Args:
            detector_id: The ID of the detector associated with the publishing destinations to update. To find the
                detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            destination_id: The ID of the publishing destination to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/publishingDestination/{DestinationId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("DestinationId", destination_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorPublishingDestinationRequestUpdatePublishingDestination
                    | DetectorPublishingDestinationRequestUpdatePublishingDestinationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_publishing_destination_error_mapper,
            request_options=request_options,
        )

    async def update_threat_intel_set(
        self,
        detector_id: str,
        threat_intel_set_id: str,
        *,
        body: (
            DetectorThreatintelsetRequestUpdateThreatIntelSet
            | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThreatIntelSetErrorBody]:
        """Updates the ThreatIntelSet specified by the ThreatIntelSet ID.

        Args:
            detector_id: The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update. To
                find the detectorId in the current Region, see the Settings page in the GuardDuty console, or run the
                ListDetectors API.
            threat_intel_set_id: The unique ID that specifies the ThreatIntelSet that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/detector/{DetectorId}/threatintelset/{ThreatIntelSetId}"),
            path_params=[param[str]("DetectorId", detector_id), param[str]("ThreatIntelSetId", threat_intel_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DetectorThreatintelsetRequestUpdateThreatIntelSet
                    | DetectorThreatintelsetRequestUpdateThreatIntelSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_threat_intel_set_error_mapper,
            request_options=request_options,
        )
