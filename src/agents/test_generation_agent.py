"""
Test Case Generation Agent
Generates comprehensive test cases from requirements
"""

from crewai import Agent, Task
from typing import Dict, List, Any
from loguru import logger


class TestGenerationAgent:
    """Agent for generating comprehensive test cases from requirements"""

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize Test Generation Agent

        Args:
            config: Agent configuration
        """
        self.config = config or {}
        self.agent = self._create_agent()

    def _create_agent(self) -> Agent:
        """Create CrewAI agent"""
        return Agent(
            role=self.config.get(
                "role",
                "Test Case Generation Specialist"
            ),
            goal=self.config.get(
                "goal",
                "Generate comprehensive test cases from requirements"
            ),
            backstory=self.config.get(
                "backstory",
                """You are a senior QA engineer with expertise in creating comprehensive
                test cases. You understand different testing types (smoke, regression, UAT)
                and generate test cases with clear steps, data, and expected results."""
            ),
            verbose=self.config.get("verbose", True),
            allow_delegation=self.config.get("allow_delegation", False),
        )

    def generate_test_cases(
        self,
        requirements: List[Dict[str, Any]],
        test_type: str = "UAT",
    ) -> Dict[str, Any]:
        """
        Generate test cases from requirements

        Args:
            requirements: List of requirements
            test_type: Type of tests (smoke, regression, UAT)

        Returns:
            Generated test cases in Xray format
        """
        logger.info(f"Generating {test_type} test cases from {len(requirements)} requirements")

        task = Task(
            description=f"""
            Generate comprehensive test cases from the following requirements.

            Test Type: {test_type}
            Requirements:
            {requirements[:10]}  # Limit to first 10 for context

            Your task:
            1. Generate positive and negative test cases for each requirement
            2. Create test steps with Action, Data, and Expected Result
            3. Assign test priorities based on requirement priority
            4. Generate appropriate labels (region, environment, test type)
            5. Suggest test data for each test case

            Output format: JSON with the following structure:
            {{
                "test_cases": [
                    {{
                        "summary": "Test case summary",
                        "action": "Action to perform",
                        "data": "Test data",
                        "expectedResult": "Expected result",
                        "priority": "high|medium|low",
                        "labels": ["label1", "label2"],
                        "requirement_id": "REQ-001"
                    }}
                ]
            }}
            """,
            agent=self.agent,
            expected_output="Test cases in Xray format",
        )

        logger.info("Test case generation task created")
        return {
            "success": True,
            "message": "Test case generation task created",
            "task": task,
        }

    def generate_test_steps(
        self,
        requirement: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Generate detailed test steps for a requirement

        Args:
            requirement: Single requirement

        Returns:
            Test steps
        """
        logger.info(f"Generating test steps for requirement: {requirement.get('id')}")

        task = Task(
            description=f"""
            Generate detailed test steps for the following requirement.

            Requirement:
            {requirement}

            Your task:
            1. Break down the requirement into actionable test steps
            2. Define the action for each step
            3. Specify test data for each step
            4. Define expected result for each step

            Output format: JSON with test steps array
            """,
            agent=self.agent,
            expected_output="Test steps JSON",
        )

        logger.info("Test steps generation task created")
        return {
            "success": True,
            "message": "Test steps generation task created",
            "task": task,
        }

    def suggest_test_data(
        self,
        test_case: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Suggest test data for a test case

        Args:
            test_case: Test case

        Returns:
            Suggested test data
        """
        logger.info(f"Suggesting test data for test case: {test_case.get('summary')}")

        task = Task(
            description=f"""
            Suggest appropriate test data for the following test case.

            Test Case:
            {test_case}

            Your task:
            1. Analyze the test case to understand data requirements
            2. Suggest valid test data
            3. Suggest invalid test data for negative testing
            4. Suggest boundary test data

            Output format: JSON with test data suggestions
            """,
            agent=self.agent,
            expected_output="Test data suggestions JSON",
        )

        logger.info("Test data suggestion task created")
        return {
            "success": True,
            "message": "Test data suggestion task created",
            "task": task,
        }
