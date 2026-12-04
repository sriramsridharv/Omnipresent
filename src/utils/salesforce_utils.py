"""
Salesforce/Jet utility functions
Based on existing xray_proxy_server.py pattern
"""

import os
import subprocess
from typing import Dict, List, Optional, Any
from loguru import logger

try:
    from simple_salesforce import Salesforce
    USE_SIMPLE_SALESFORCE = True
except ImportError:
    USE_SIMPLE_SALESFORCE = False
    logger.warning("simple-salesforce not installed. Will use Salesforce CLI subprocess method.")


class SalesforceClient:
    """Salesforce/Jet API client"""

    def __init__(
        self,
        instance_url: str = None,
        access_token: str = None,
        username: str = None,
    ):
        """
        Initialize Salesforce client

        Args:
            instance_url: Salesforce instance URL
            access_token: OAuth access token
            username: Salesforce username
        """
        self.instance_url = instance_url or os.environ.get(
            "SF_INSTANCE_URL", "https://jet-dell.my.salesforce.com"
        )
        self.access_token = access_token or os.environ.get("SF_ACCESS_TOKEN")
        self.username = username or os.environ.get("SF_USERNAME")

        self.sf = None

        # Initialize simple-salesforce if available
        if USE_SIMPLE_SALESFORCE and self.access_token:
            try:
                self.sf = Salesforce(
                    instance_url=self.instance_url,
                    session_id=self.access_token,
                )
                logger.info("Salesforce connection initialized via simple-salesforce")
            except Exception as e:
                logger.warning(f"Failed to initialize Salesforce connection: {e}")
                logger.info("Will use Salesforce CLI subprocess method instead.")
        else:
            logger.info("Salesforce OAuth token not configured. Will use Salesforce CLI subprocess method.")

    def get_case_details(self, case_number: str) -> Dict[str, Any]:
        """
        Fetch case details from Salesforce

        Args:
            case_number: Case number

        Returns:
            Case details
        """
        if self.sf:
            return self._get_case_via_sdk(case_number)
        else:
            return self._get_case_via_cli(case_number)

    def _get_case_via_sdk(self, case_number: str) -> Dict[str, Any]:
        """Get case details using simple-salesforce SDK"""
        try:
            query = f"SELECT Id, CaseNumber, Subject, Description, Status, Priority FROM Case WHERE CaseNumber = '{case_number}'"
            result = self.sf.query(query)

            if result["totalSize"] > 0:
                case = result["records"][0]
                logger.info(f"Retrieved case {case_number} via SDK")
                return {"success": True, "data": case}
            else:
                logger.warning(f"Case {case_number} not found")
                return {"success": False, "error": "Case not found"}

        except Exception as e:
            logger.error(f"Error getting case via SDK: {e}")
            return {"success": False, "error": str(e)}

    def _get_case_via_cli(self, case_number: str) -> Dict[str, Any]:
        """Get case details using Salesforce CLI"""
        try:
            command = [
                "sf",
                "data",
                "query",
                "--query",
                f"SELECT Id, CaseNumber, Subject, Description, Status, Priority FROM Case WHERE CaseNumber = '{case_number}'",
                "--json",
            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode == 0:
                import json
                data = json.loads(result.stdout)
                logger.info(f"Retrieved case {case_number} via CLI")
                return {"success": True, "data": data}
            else:
                logger.error(f"Error getting case via CLI: {result.stderr}")
                return {"success": False, "error": result.stderr}

        except Exception as e:
            logger.error(f"Error getting case via CLI: {e}")
            return {"success": False, "error": str(e)}

    def update_case_status(
        self,
        case_number: str,
        status: str,
        comment: str = None,
    ) -> Dict[str, Any]:
        """
        Update case status in Salesforce

        Args:
            case_number: Case number
            status: New status
            comment: Optional comment

        Returns:
            Update result
        """
        if self.sf:
            return self._update_case_via_sdk(case_number, status, comment)
        else:
            return self._update_case_via_cli(case_number, status, comment)

    def _update_case_via_sdk(
        self,
        case_number: str,
        status: str,
        comment: str = None,
    ) -> Dict[str, Any]:
        """Update case status using simple-salesforce SDK"""
        try:
            # First get the case ID
            query = f"SELECT Id FROM Case WHERE CaseNumber = '{case_number}'"
            result = self.sf.query(query)

            if result["totalSize"] == 0:
                return {"success": False, "error": "Case not found"}

            case_id = result["records"][0]["Id"]

            # Update the case
            update_data = {"Status": status}
            if comment:
                update_data["Description"] = comment

            self.sf.Case.update(case_id, update_data)
            logger.info(f"Updated case {case_number} status to {status} via SDK")
            return {"success": True, "status": status}

        except Exception as e:
            logger.error(f"Error updating case via SDK: {e}")
            return {"success": False, "error": str(e)}

    def _update_case_via_cli(
        self,
        case_number: str,
        status: str,
        comment: str = None,
    ) -> Dict[str, Any]:
        """Update case status using Salesforce CLI"""
        try:
            # First get the case ID
            query_command = [
                "sf",
                "data",
                "query",
                "--query",
                f"SELECT Id FROM Case WHERE CaseNumber = '{case_number}'",
                "--json",
            ]

            result = subprocess.run(
                query_command,
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode != 0:
                return {"success": False, "error": result.stderr}

            import json
            data = json.loads(result.stdout)

            if not data["result"]["totalSize"] > 0:
                return {"success": False, "error": "Case not found"}

            case_id = data["result"]["records"][0]["Id"]

            # Update the case
            update_command = [
                "sf",
                "data",
                "update",
                "record",
                "--sobject",
                "Case",
                "--record-id",
                case_id,
                "--values",
                f"Status='{status}'",
            ]

            if comment:
                update_command.extend(["--values", f"Description='{comment}'"])

            result = subprocess.run(
                update_command,
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode == 0:
                logger.info(f"Updated case {case_number} status to {status} via CLI")
                return {"success": True, "status": status}
            else:
                logger.error(f"Error updating case via CLI: {result.stderr}")
                return {"success": False, "error": result.stderr}

        except Exception as e:
            logger.error(f"Error updating case via CLI: {e}")
            return {"success": False, "error": str(e)}

    def query_test_data(
        self,
        object_type: str,
        filters: Dict[str, Any] = None,
        fields: List[str] = None,
    ) -> Dict[str, Any]:
        """
        Query test data from Salesforce objects

        Args:
            object_type: Salesforce object type (e.g., Account, Contact)
            filters: Filter conditions
            fields: Fields to retrieve

        Returns:
            Query results
        """
        if self.sf:
            return self._query_via_sdk(object_type, filters, fields)
        else:
            return self._query_via_cli(object_type, filters, fields)

    def _query_via_sdk(
        self,
        object_type: str,
        filters: Dict[str, Any] = None,
        fields: List[str] = None,
    ) -> Dict[str, Any]:
        """Query data using simple-salesforce SDK"""
        try:
            # Build SOQL query
            field_list = ", ".join(fields or ["Id"])
            where_clause = ""

            if filters:
                conditions = []
                for key, value in filters.items():
                    if isinstance(value, str):
                        conditions.append(f"{key} = '{value}'")
                    else:
                        conditions.append(f"{key} = {value}")
                where_clause = " WHERE " + " AND ".join(conditions)

            query = f"SELECT {field_list} FROM {object_type}{where_clause}"
            result = self.sf.query(query)

            logger.info(f"Queried {object_type} via SDK, found {result['totalSize']} records")
            return {"success": True, "data": result}

        except Exception as e:
            logger.error(f"Error querying via SDK: {e}")
            return {"success": False, "error": str(e)}

    def _query_via_cli(
        self,
        object_type: str,
        filters: Dict[str, Any] = None,
        fields: List[str] = None,
    ) -> Dict[str, Any]:
        """Query data using Salesforce CLI"""
        try:
            # Build SOQL query
            field_list = ", ".join(fields or ["Id"])
            where_clause = ""

            if filters:
                conditions = []
                for key, value in filters.items():
                    if isinstance(value, str):
                        conditions.append(f"{key} = '{value}'")
                    else:
                        conditions.append(f"{key} = {value}")
                where_clause = " WHERE " + " AND ".join(conditions)

            query = f"SELECT {field_list} FROM {object_type}{where_clause}"

            command = [
                "sf",
                "data",
                "query",
                "--query",
                query,
                "--json",
            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode == 0:
                import json
                data = json.loads(result.stdout)
                logger.info(f"Queried {object_type} via CLI, found {data['result']['totalSize']} records")
                return {"success": True, "data": data}
            else:
                logger.error(f"Error querying via CLI: {result.stderr}")
                return {"success": False, "error": result.stderr}

        except Exception as e:
            logger.error(f"Error querying via CLI: {e}")
            return {"success": False, "error": str(e)}
