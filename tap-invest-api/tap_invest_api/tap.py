"""InvestAPI tap class."""

from __future__ import annotations

import sys

from singer_sdk import Tap
from singer_sdk import typing as th  # JSON schema typing helpers

# TODO: Import your custom stream types here:
from tap_invest_api import streams

if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing_extensions import override


class TapInvestAPI(Tap):
    """Singer tap for InvestAPI."""

    name = "tap-invest-api"

    # TODO: Update this section with the actual config values you expect:
    config_jsonschema = th.PropertiesList(
        th.Property(
            "api_url",
            th.StringType(nullable=False),
            required=True,
            title="API URL",
            description="Базовый URL сервера",
        ),
        th.Property(
            "access_token_url",
            th.StringType(nullable=False),
            required=True,
            title="Access Token URL",
            description="URL для получения токена OAuth",
        ),
        th.Property(
            "client_id",
            th.StringType(),
            required=True,
            title="Client ID",
            description="Логин для авторизации",
        ),
        th.Property(
            "client_secret",
            th.StringType(nullable=False),
            required=True,
            secret=True,
            title="Client Secret",
            description="Пароль для авторизации",
        ),
        th.Property(
            "key_field",
            th.StringType(nullable=False),
            required=True,
            title="Key Field",
            description="Идентификатор отчета",
        ),
    ).to_dict()

    @override
    def discover_streams(self) -> list[streams.InvestAPIStream]:
        """Return a list of discovered streams.

        Returns:
            A list of discovered streams.
        """
        return [
            streams.CheckResultsStream(self),
            streams.ReportStatusStream(self),
        ]


if __name__ == "__main__":
    TapInvestAPI.cli()
