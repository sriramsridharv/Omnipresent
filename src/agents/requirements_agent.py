"""
Requirements Analysis Agent
Analyzes FRD documents and extracts testable requirements
"""

from crewai import Agent, Task
from typing import Dict, List, Any
from loguru import logger


class RequirementsAnalysisAgent:
    """Agent for analyzing FRD documents and extracting testable requirements"""

    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize Requirements Analysis Agent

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
                "Requirements Analysis Specialist"
            ),
            goal=self.config.get(
                "goal",
                "Analyze FRD documents and extract testable requirements"
            ),
            backstory=self.config.get(
                "backstory",
                """You are an expert QA analyst with deep experience in parsing
                functional requirement documents and identifying testable requirements.
                You excel at extracting acceptance criteria and categorizing requirements."""
            ),
            verbose=self.config.get("verbose", True),
            allow_delegation=self.config.get("allow_delegation", False),
        )

    def analyze_frd_document(
        self,
        document_path: str,
        document_content: str = None,
    ) -> Dict[str, Any]:
        """
        Analyze FRD document and extract requirements

        Args:
            document_path: Path to FRD document
            document_content: Document content (if already loaded)

        Returns:
            Structured requirements JSON
        """
        logger.info(f"Analyzing FRD document: {document_path}")

        # If content not provided, load it
        if not document_content:
            from src.utils.file_utils import read_file
            document_content = read_file(document_path)

        # Create task for analysis
        task = Task(
            description=f"""
            Analyze the following FRD document and extract testable requirements.

            Document Path: {document_path}

            Document Content:
            {document_content[:10000]}  # Limit to first 10k chars

            Your task:
            1. Extract all functional requirements
            2. Identify acceptance criteria for each requirement
            3. Categorize requirements by type (functional, non-functional, UI)
            4. Assign priority to each requirement (high, medium, low)
            5. Generate unique requirement IDs

            Output format: JSON with the following structure:
            {{
                "requirements": [
                    {{
                        "id": "REQ-001",
                        "title": "Requirement title",
                        "type": "functional|non-functional|UI",
                        "description": "Detailed description",
                        "acceptance_criteria": ["criteria1", "criteria2"],
                        "priority": "high|medium|low"
                    }}
                ]
            }}
            """,
            agent=self.agent,
            expected_output="Structured requirements JSON",
        )

        # Execute task (this would be done by CrewAI crew in production)
        # For now, return a placeholder
        logger.info("Requirements analysis task created")
        return {
            "success": True,
            "message": "Requirements analysis task created",
            "task": task,
        }

    def extract_requirements_from_text(
        self,
        text: str,
    ) -> Dict[str, Any]:
        """
        Extract testable requirements from text

        Args:
            text: Text containing requirements

        Returns:
            Structured requirements JSON
        """
        logger.info("Extracting requirements from text")

        task = Task(
            description=f"""
            Extract testable requirements from the following text.

            Text:
            {text[:5000]}

            Your task:
            1. Identify all testable requirements
            2. Extract acceptance criteria
            3. Categorize by type
            4. Assign priority

            Output format: JSON with requirements array
            """,
            agent=self.agent,
            expected_output="Structured requirements JSON",
        )

        logger.info("Requirements extraction task created")
        return {
            "success": True,
            "message": "Requirements extraction task created",
            "task": task,
        }

    def categorize_requirements(
        self,
        requirements: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Categorize requirements by type

        Args:
            requirements: List of requirements

        Returns:
            Categorized requirements
        """
        logger.info(f"Categorizing {len(requirements)} requirements")

        categories = {
            "functional": [],
            "non-functional": [],
            "UI": [],
        }

        for req in requirements:
            req_type = req.get("type", "functional")
            if req_type in categories:
                categories[req_type].append(req)
            else:
                categories["functional"].append(req)

        logger.info(f"Categorized requirements: functional={len(categories['functional'])}, "
                   f"non-functional={len(categories['non-functional'])}, UI={len(categories['UI'])}")

        return {
            "success": True,
            "categories": categories,
        }
