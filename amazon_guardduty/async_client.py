from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.admin import AsyncAdmin
from .apis.administrator_api import AsyncAdministratorApi
from .apis.association import AsyncAssociation
from .apis.custom_detection_rule import AsyncCustomDetectionRule
from .apis.detector import AsyncDetector
from .apis.filter import AsyncFilter
from .apis.findings import AsyncFindings
from .apis.investigation_api import AsyncInvestigationApi
from .apis.invitation_api import AsyncInvitationApi
from .apis.ipset import AsyncIpset
from .apis.malware_protection_plan import AsyncMalwareProtectionPlan
from .apis.malware_scan_api import AsyncMalwareScanApi
from .apis.master_api import AsyncMasterApi
from .apis.member_api import AsyncMemberApi
from .apis.operations import AsyncOperations
from .apis.publishingdestination import AsyncPublishingdestination
from .apis.tags import AsyncTags
from .apis.threatentityset import AsyncThreatentityset
from .apis.threatintelset import AsyncThreatintelset
from .apis.trustedentityset import AsyncTrustedentityset
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGuarddutyClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonGuarddutyClient(BaseAmazonGuarddutyClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonGuarddutyClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_GUARDDUTY_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def admin(self) -> AsyncAdmin:
        return AsyncAdmin(self._raw_client, self._server, self._auth)

    @cached_property
    def administrator_api(self) -> AsyncAdministratorApi:
        return AsyncAdministratorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def association(self) -> AsyncAssociation:
        return AsyncAssociation(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_detection_rule(self) -> AsyncCustomDetectionRule:
        return AsyncCustomDetectionRule(self._raw_client, self._server, self._auth)

    @cached_property
    def detector(self) -> AsyncDetector:
        return AsyncDetector(self._raw_client, self._server, self._auth)

    @cached_property
    def filter(self) -> AsyncFilter:
        return AsyncFilter(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> AsyncFindings:
        return AsyncFindings(self._raw_client, self._server, self._auth)

    @cached_property
    def investigation_api(self) -> AsyncInvestigationApi:
        return AsyncInvestigationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def invitation_api(self) -> AsyncInvitationApi:
        return AsyncInvitationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipset(self) -> AsyncIpset:
        return AsyncIpset(self._raw_client, self._server, self._auth)

    @cached_property
    def malware_protection_plan(self) -> AsyncMalwareProtectionPlan:
        return AsyncMalwareProtectionPlan(self._raw_client, self._server, self._auth)

    @cached_property
    def malware_scan_api(self) -> AsyncMalwareScanApi:
        return AsyncMalwareScanApi(self._raw_client, self._server, self._auth)

    @cached_property
    def master_api(self) -> AsyncMasterApi:
        return AsyncMasterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def member_api(self) -> AsyncMemberApi:
        return AsyncMemberApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def publishingdestination(self) -> AsyncPublishingdestination:
        return AsyncPublishingdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def threatentityset(self) -> AsyncThreatentityset:
        return AsyncThreatentityset(self._raw_client, self._server, self._auth)

    @cached_property
    def threatintelset(self) -> AsyncThreatintelset:
        return AsyncThreatintelset(self._raw_client, self._server, self._auth)

    @cached_property
    def trustedentityset(self) -> AsyncTrustedentityset:
        return AsyncTrustedentityset(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonGuarddutyClient
