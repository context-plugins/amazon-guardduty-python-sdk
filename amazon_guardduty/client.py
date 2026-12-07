from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.admin import Admin
from .apis.administrator_api import AdministratorApi
from .apis.association import Association
from .apis.custom_detection_rule import CustomDetectionRule
from .apis.detector import Detector
from .apis.filter import Filter
from .apis.findings import Findings
from .apis.investigation_api import InvestigationApi
from .apis.invitation_api import InvitationApi
from .apis.ipset import Ipset
from .apis.malware_protection_plan import MalwareProtectionPlan
from .apis.malware_scan_api import MalwareScanApi
from .apis.master_api import MasterApi
from .apis.member_api import MemberApi
from .apis.operations import Operations
from .apis.publishingdestination import Publishingdestination
from .apis.tags import Tags
from .apis.threatentityset import Threatentityset
from .apis.threatintelset import Threatintelset
from .apis.trustedentityset import Trustedentityset
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGuarddutyClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonGuarddutyClient(BaseAmazonGuarddutyClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def admin(self) -> Admin:
        return Admin(self._raw_client, self._server, self._auth)

    @cached_property
    def administrator_api(self) -> AdministratorApi:
        return AdministratorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def association(self) -> Association:
        return Association(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_detection_rule(self) -> CustomDetectionRule:
        return CustomDetectionRule(self._raw_client, self._server, self._auth)

    @cached_property
    def detector(self) -> Detector:
        return Detector(self._raw_client, self._server, self._auth)

    @cached_property
    def filter(self) -> Filter:
        return Filter(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> Findings:
        return Findings(self._raw_client, self._server, self._auth)

    @cached_property
    def investigation_api(self) -> InvestigationApi:
        return InvestigationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def invitation_api(self) -> InvitationApi:
        return InvitationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipset(self) -> Ipset:
        return Ipset(self._raw_client, self._server, self._auth)

    @cached_property
    def malware_protection_plan(self) -> MalwareProtectionPlan:
        return MalwareProtectionPlan(self._raw_client, self._server, self._auth)

    @cached_property
    def malware_scan_api(self) -> MalwareScanApi:
        return MalwareScanApi(self._raw_client, self._server, self._auth)

    @cached_property
    def master_api(self) -> MasterApi:
        return MasterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def member_api(self) -> MemberApi:
        return MemberApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def publishingdestination(self) -> Publishingdestination:
        return Publishingdestination(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def threatentityset(self) -> Threatentityset:
        return Threatentityset(self._raw_client, self._server, self._auth)

    @cached_property
    def threatintelset(self) -> Threatintelset:
        return Threatintelset(self._raw_client, self._server, self._auth)

    @cached_property
    def trustedentityset(self) -> Trustedentityset:
        return Trustedentityset(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonGuarddutyClient
