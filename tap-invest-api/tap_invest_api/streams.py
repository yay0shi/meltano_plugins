"""Stream type classes for tap-invest-api."""

from __future__ import annotations

import sys

from typing import Any

from singer_sdk import typing as th  # JSON Schema typing helpers

from tap_invest_api.client import InvestAPIStream

if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing_extensions import override
    
# TODO: - Override `UsersStream` and `GroupsStream` with your own stream definition.
#       - Copy-paste as many times as needed to create multiple stream types.


class CheckResultsStream(InvestAPIStream):
    """Define custom stream."""

    name = "check_results"
    path = "/api/v2/entities/krasnoyarskg/BasedInvestReport"
    primary_keys = ("keyField",)
    replication_key = None
    # Optionally, you may also use `schema_filepath` in place of `schema`:
    # schema_filepath = SCHEMAS_DIR / "users.json"
    schema = th.PropertiesList(
        th.Property(
            "keyField", 
            th.StringType),
        th.Property(
            "intersectBordersCheck",
            th.StringType),
        th.Property(
            "pzzCheckResult",
            th.StringType),
        th.Property(
            "otherBordersCheckResult",
            th.StringType),
        th.Property(
            "powerRNGP",
            th.IntegerType),
    ).to_dict()

    @override
    def prepare_request_payload(
        self,
        context: dict | None,
        next_page_token: Any | None,
    ) -> dict | None:
        """
        Forming the JSON body of a POST request.
        """
        #  Retrieve the report ID passed by the user at startup
        report_id = self.config.get("key_field")

        # Returning the structure
        return {
            "paths": [
                "KeyField",
                "IntersectBordersCheck",
                "PzzCheckResult",
                "OtherBordersCheckResult",
                "PowerRNGP"
            ],
            "filter": {
                "operator": "and",
                "criterions": [
                    {
                        "operator": "eq",
                        "property": {
                            "alias": "KeyField",
                            "type": "field"
                        },
                        "value": report_id
                    }
                ]
            }
        }

class ReportStatusStream(InvestAPIStream):
    """Define custom stream."""

    name = "report_statuses"
    path = "/api/v2/entities/krasnoyarskg/BasedInvestReport"
    primary_keys = ("keyField",)
    replication_key = None

    records_jsonpath = "$"
    # Optionally, you may also use `schema_filepath` in place of `schema`:
    # schema_filepath = SCHEMAS_DIR / "users.json"
    schema = th.PropertiesList(
        th.Property(
            "keyField", 
            th.StringType),
        th.Property(
            "status",
            th.StringType),
    ).to_dict()

    @override
    def prepare_request_payload(
        self,
        context: dict | None,
        next_page_token: Any | None,
    ) -> dict | None:
        """
        Forming the JSON body of a POST request.
        """
        #  Retrieve the report ID passed by the user at startup
        report_id = self.config.get("key_field")

        # Returning the structure
        return {
            "paths": [
                "InvestRepStatus/InvestReportStatus/Name"
            ],
            "filter": {
                "operator": "and",
                "criterions": [
                    {
                        "operator": "eq",
                        "property": {
                            "alias": "KeyField",
                            "type": "field"
                        },
                        "value": report_id
                    }
                ]
            }
        }
