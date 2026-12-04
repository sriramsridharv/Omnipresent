"""
Jira/Xray utility functions
Based on existing xray_proxy_server.py pattern
"""

import os
import urllib3
import requests
from typing import Dict, List, Optional, Any
from loguru import logger

# Disable SSL warnings for internal tools
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class JiraClient:
    """Jira/Xray API client"""

    def __init__(
        self,
        base_url: str = None,
        pat_token: str = None,
        project_key: str = None,
    ):
        """
        Initialize Jira client

        Args:
            base_url: Jira base URL (default: from env JIRA_BASE_URL)
            pat_token: Personal Access Token (default: from env JIRA_PAT_TOKEN)
            project_key: Project key (default: from env JIRA_PROJECT_KEY)
        """
        self.base_url = base_url or os.environ.get("JIRA_BASE_URL", "https://jira.dell.com")
        self.pat_token = pat_token or os.environ.get("JIRA_PAT_TOKEN")
        self.project_key = project_key or os.environ.get("JIRA_PROJECT_KEY", "DTXUAT")
        self.xray_api_base = f"{self.base_url}/rest/raven/1.0/api"

        self.headers = {
            "Authorization": f"Bearer {self.pat_token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.session.verify = False

        logger.info(f"JiraClient initialized for project: {self.project_key}")

    def create_test_issue(
        self,
        summary: str,
        description: str,
        labels: List[str] = None,
        priority: str = "Medium",
        test_type: str = "Functional",
    ) -> Dict[str, Any]:
        """
        Create a test issue in Jira

        Args:
            summary: Test case summary
            description: Test case description
            labels: List of labels
            priority: Test priority (Low, Medium, High)
            test_type: Test type (Functional, UI, Performance)

        Returns:
            Response with issue key and details
        """
        url = f"{self.base_url}/rest/api/2/issue"

        payload = {
            "fields": {
                "project": {"key": self.project_key},
                "summary": summary,
                "description": description,
                "issuetype": {"name": "Test"},
                "priority": {"name": priority},
                "labels": labels or [],
                "customfield_12000": test_type,  # Test Type custom field
            }
        }

        try:
            response = self.session.post(url, json=payload)
            response.raise_for_status()
            result = response.json()
            logger.info(f"Created test issue: {result['key']}")
            return {"success": True, "key": result["key"], "data": result}
        except Exception as e:
            logger.error(f"Error creating test issue: {e}")
            return {"success": False, "error": str(e)}

    def create_test_execution(
        self,
        test_keys: List[str],
        test_plan_id: str = None,
        execution_name: str = None,
    ) -> Dict[str, Any]:
        """
        Create a test execution and link tests

        Args:
            test_keys: List of test issue keys
            test_plan_id: Test plan ID to link
            execution_name: Name for the execution

        Returns:
            Response with execution ID and details
        """
        url = f"{self.xray_api_base}/testexec"

        payload = {
            "testIssueKeys": test_keys,
            "testPlanKey": test_plan_id,
            "name": execution_name or "Automated Test Execution",
        }

        try:
            response = self.session.post(url, json=payload)
            response.raise_for_status()
            result = response.json()
            logger.info(f"Created test execution: {result.get('key', 'N/A')}")
            return {"success": True, "key": result.get("key"), "data": result}
        except Exception as e:
            logger.error(f"Error creating test execution: {e}")
            return {"success": False, "error": str(e)}

    def update_test_status(
        self,
        execution_id: str,
        test_key: str,
        status: str = "PASS",
        comment: str = None,
    ) -> Dict[str, Any]:
        """
        Update test execution status

        Args:
            execution_id: Test execution ID
            test_key: Test issue key
            status: Test status (PASS, FAIL, TODO)
            comment: Optional comment

        Returns:
            Response with update status
        """
        url = f"{self.xray_api_base}/testexec/{execution_id}/test/{test_key}"

        payload = {
            "status": status,
            "comment": comment,
        }

        try:
            response = self.session.put(url, json=payload)
            response.raise_for_status()
            logger.info(f"Updated test {test_key} status to {status}")
            return {"success": True, "status": status}
        except Exception as e:
            logger.error(f"Error updating test status: {e}")
            return {"success": False, "error": str(e)}

    def query_test_results(self, execution_id: str) -> Dict[str, Any]:
        """
        Query test execution results

        Args:
            execution_id: Test execution ID

        Returns:
            Test execution results
        """
        url = f"{self.xray_api_base}/testexec/{execution_id}"

        try:
            response = self.session.get(url)
            response.raise_for_status()
            result = response.json()
            return {"success": True, "data": result}
        except Exception as e:
            logger.error(f"Error querying test results: {e}")
            return {"success": False, "error": str(e)}

    def get_issue(self, issue_key: str) -> Dict[str, Any]:
        """
        Get issue details by key

        Args:
            issue_key: Jira issue key

        Returns:
            Issue details
        """
        url = f"{self.base_url}/rest/api/2/issue/{issue_key}"

        try:
            response = self.session.get(url)
            response.raise_for_status()
            result = response.json()
            return {"success": True, "data": result}
        except Exception as e:
            logger.error(f"Error getting issue {issue_key}: {e}")
            return {"success": False, "error": str(e)}

    def search_issues(
        self,
        jql: str,
        max_results: int = 50,
    ) -> Dict[str, Any]:
        """
        Search issues using JQL

        Args:
            jql: JQL query string
            max_results: Maximum results to return

        Returns:
            Search results
        """
        url = f"{self.base_url}/rest/api/2/search"

        params = {
            "jql": jql,
            "maxResults": max_results,
        }

        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            result = response.json()
            return {"success": True, "data": result}
        except Exception as e:
            logger.error(f"Error searching issues: {e}")
            return {"success": False, "error": str(e)}


def format_test_description(test_data: Dict[str, Any]) -> str:
    """
    Format test case description from test data

    Args:
        test_data: Test case data with action, data, expected_result

    Returns:
        Formatted markdown description
    """
    return f"""*Action:*
{test_data.get('action', '')}

*Data:*
{test_data.get('data', '')}

*Expected Result:*
{test_data.get('expectedResult', '')}
"""


def extract_labels(test_data: Dict[str, Any]) -> List[str]:
    """
    Extract labels from test data

    Args:
        test_data: Test case data

    Returns:
        List of labels
    """
    labels = []

    # Region label
    region = test_data.get("crqRegion", "")
    if region:
        labels.append(region)

    # Country code from summary
    summary = test_data.get("summary", "")
    if "-" in summary:
        parts = summary.split("-")
        if len(parts) >= 2:
            labels.append(parts[1].strip())

    # Environment label
    environment = test_data.get("environment", "")
    if environment:
        labels.append(environment)

    # Test type label
    test_type = test_data.get("testType", "")
    if test_type:
        labels.append(test_type)

    return labels
