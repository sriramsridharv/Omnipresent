# Sriram's QA AI Agent

A custom multi-agent AI coding system for QA automation, test case generation, and enterprise testing.

**Based on:** awesome-ai-coding-agents (vinkius-labs)
**Customized for:** QA Automation, Test Generation, and Enterprise Testing
**Primary Domains:** Dell.com, Salesforce/Jet, Jira/Xray

---

## Features

- **Requirements Analysis** - Parse FRD documents and extract testable requirements
- **Test Case Generation** - Generate comprehensive test cases from requirements
- **FRD Test Case Generator** - Specialized agent for generating production-ready test cases from FRD documents in strict CSV format
- **Test Execution** - Run Playwright/Cypress tests with AI-powered failure analysis
- **Jira Integration** - Create and manage test issues in Jira/Xray
- **Salesforce Integration** - Fetch case details and update status
- **Web Automation** - Perform web automation using Playwright
- **Multi-Agent Orchestration** - CrewAI-based agent coordination

---

## Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+ (for Playwright/Cypress)
- Jira access with PAT token
- Salesforce access (optional)
- OpenAI API key (for FRD test case generation)

### Installation

```bash
# Clone the repository
cd sriram-qa-ai-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env with your credentials
# Add your Jira PAT token, Salesforce credentials, OpenAI API key, etc.
```

### Configuration

Edit `.env` file with your credentials:

```bash
# AI/LLM
OPENAI_API_KEY=your_openai_key
DSX_API_KEY=your_dell_dsx_key

# Jira
JIRA_BASE_URL=https://jira.dell.com
JIRA_PAT_TOKEN=your_pat_token
JIRA_PROJECT_KEY=DTXUAT

# Salesforce
SF_INSTANCE_URL=https://jet-dell.my.salesforce.com
SF_ACCESS_TOKEN=your_oauth_token
SF_USERNAME=your_username
```

---

## Usage

### FRD Test Case Generator (Standalone)

The easiest way to generate test cases from FRD documents:

```bash
# From command line
python standalone_frd_test_generator.py --frd-file "FRD - Agent Smith Offer Page UX.docx" --output test_cases.csv

# Or with text input
python standalone_frd_test_generator.py --frd-text "User Story: As a customer, I want to..." --output test_cases.csv

# With custom environment and repo path
python standalone_frd_test_generator.py --frd-file "FRD.docx" --environment-id "UAT-001" --repo-path "/tests/uat" --output test_cases.csv
```

### FRD Test Case Generator (Python API)

```python
from standalone_frd_test_generator import StandaloneFRDTestGenerator

# Initialize generator
generator = StandaloneFRDTestGenerator()

# Load FRD content
with open("FRD - Agent Smith Offer Page UX.docx", "r") as f:
    frd_content = f.read()

# Generate test cases
csv_content = generator.generate_test_cases(
    frd_content=frd_content,
    environment_id="UAT-001",
    repo_path="/tests/uat/offer_page",
)

# Save to file
with open("test_cases.csv", "w") as f:
    f.write(csv_content)
```

### FRD Test Case Agent (CrewAI)

```python
from src.agents import FRDTestCaseAgent

# Initialize agent
agent = FRDTestCaseAgent()

# Generate test cases
result = agent.generate_test_cases_from_frd(
    frd_content=frd_content,
    environment_id="UAT-001",
    repo_path="/tests/uat/offer_page",
)
```

### Other Agents

#### Example 1: Requirements Analysis

```python
from src.agents import RequirementsAnalysisAgent

agent = RequirementsAnalysisAgent()
result = agent.analyze_frd_document("FRD - Agent Smith Offer Page UX.docx")
```

#### Example 2: Test Case Generation

```python
from src.agents import TestGenerationAgent

agent = TestGenerationAgent()
result = agent.generate_test_cases(requirements, test_type="UAT")
```

#### Example 3: Jira Integration

```python
from src.utils import JiraClient

jira = JiraClient()
result = jira.create_test_issue(
    summary="Verify user login",
    description="Test case for login functionality",
    labels=["smoke", "authentication"],
)
```

---

## FRD Test Case Generator Features

The FRD Test Case Generator is a specialized agent that:

- **Analyzes FRD documents** - Parses functional requirements, user stories, acceptance criteria
- **Generates comprehensive test cases** - Covers Happy Path, Negative, Boundary, Edge Cases, Validations, Business Rules
- **Strict CSV output format** - Follows exact RFC 4180 CSV syntax with specific field definitions
- **Variation handling** - Intelligently groups variations under single test case IDs
- **No duplicate test cases** - Achieves complete coverage without redundancy
- **Ordered by requirement** - Happy Path → Negative → Boundary/Edge sequence

### CSV Output Format

```csv
Test Case ID,Summary,Action,Data,Expected Result,CRQ (Region),Environment (JET ID),Test Repository Path
TC_001,Verify user login with valid credentials,1. Enter valid username; 2. Enter valid password; 3. Click login,Req: REQ-001; Pre-req: User account exists,User is redirected to dashboard,GLOBAL,UAT-001,/tests/uat/login
,Verify user login with invalid password,1. Enter valid username; 2. Enter invalid password; 3. Click login,Req: REQ-001; Pre-req: User account exists,Error message displayed,GLOBAL,UAT-001,/tests/uat/login
```

---

## Project Structure

```
sriram-qa-ai-agent/
├── README.md
├── requirements.txt
├── .env.example
├── standalone_frd_test_generator.py  # Standalone FRD test generator
├── config/
│   ├── agent_config.yaml
│   └── mcp_config.json
├── src/
│   ├── agents/              # Individual AI agents
│   │   ├── frd_test_case_agent.py  # FRD test case generator
│   │   ├── requirements_agent.py
│   │   ├── test_generation_agent.py
│   │   └── ...
│   ├── mcp_servers/          # MCP server implementations
│   ├── utils/                # Shared utility functions
│   └── crew/                 # CrewAI orchestration
├── examples/                 # Example usage
│   └── frd_test_case_generator.py
├── templates/               # Test case and requirement templates
├── tests/                    # Unit and integration tests
└── docs/                     # Documentation
```

---

## Architecture

### Multi-Agent System

```
┌─────────────────────────────────────────────────────────────┐
│                    QA AUTOMATION ORCHESTRATOR                │
│                      (CrewAI Crew)                           │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────▼────────┐  ┌────────▼────────┐  ┌────────▼────────┐
│ Requirements   │  │   Test Case     │  │   Test          │
│ Analysis Agent │  │  Generator      │  │  Execution      │
└────────────────┘  └─────────────────┘  └─────────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
┌───────▼────────┐  ┌────────▼────────┐  ┌────────▼────────┐
│   Jira         │  │   Salesforce    │  │   Web           │
│ Integration    │  │   Integration   │  │   Automation    │
│   Agent        │  │   Agent        │  │   Agent         │
└────────────────┘  └─────────────────┘  └─────────────────┘
```

---

## Documentation

- [Setup Guide](SETUP_GUIDE.md) - Detailed setup and usage instructions
- [Discovery Report](../DISCOVERY_REPORT.md) - Environment analysis
- [Design Document](../AI_AGENT_DESIGN.md) - System design
- [Project Summary](../PROJECT_SUMMARY.md) - Project overview

---

## Development

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_agents.py

# Run with coverage
pytest --cov=src tests/
```

### Development Mode

```bash
# Set environment variables
export LOG_LEVEL=DEBUG

# Run with verbose logging
python src/crew/qa_orchestrator.py --verbose
```

---

## Contributing

This is a personal project for Sriram's QA automation work. Contributions should follow the existing coding standards and architectural patterns.

---

## License

Internal use only. Dell Technologies.

---

## Support

For issues or questions, contact Sriram Sridhar.

---

**Version:** 1.1
**Last Updated:** December 7, 2026
