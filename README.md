# Sriram's QA AI Agent

A custom multi-agent AI coding system for QA automation, test case generation, and enterprise testing.

**Based on:** awesome-ai-coding-agents (vinkius-labs)
**Customized for:** QA Automation, Test Generation, and Enterprise Testing
**Primary Domains:** Dell.com, Salesforce/Jet, Jira/Xray

---

## Features

- **Requirements Analysis** - Parse FRD documents and extract testable requirements
- **Test Case Generation** - Generate comprehensive test cases from requirements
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
# Add your Jira PAT token, Salesforce credentials, etc.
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

### Usage

#### Example 1: FRD to Test Cases

```python
from src.crew.qa_orchestrator import QAOrchestrator

orchestrator = QAOrchestrator()

result = orchestrator.run_frd_to_test_pipeline(
    frd_path="FRD - Agent Smith Offer Page UX.docx",
    test_type="UAT",
    project_key="DTXUAT"
)

print(result)
```

#### Example 2: Execute Tests and Analyze

```python
from src.agents.test_execution_agent import TestExecutionAgent

agent = TestExecutionAgent()

result = agent.execute_and_analyze(
    test_suite="smoke",
    environment="UAT"
)

print(result["analysis"])
```

#### Example 3: Create Jira Test Issues

```python
from src.agents.jira_agent import JiraAgent

agent = JiraAgent()

result = agent.create_test_issues(
    test_cases=test_cases,
    test_plan_id="PLAN-123"
)

print(result["issue_keys"])
```

---

## Project Structure

```
sriram-qa-ai-agent/
├── README.md
├── requirements.txt
├── .env.example
├── config/
│   ├── agent_config.yaml
│   └── mcp_config.json
├── src/
│   ├── agents/              # Individual AI agents
│   ├── mcp_servers/          # MCP server implementations
│   ├── utils/                # Shared utility functions
│   └── crew/                 # CrewAI orchestration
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

### MCP Servers

- **Jira MCP Server** - Jira/Xray operations
- **Salesforce MCP Server** - Salesforce/Jet operations
- **Document Processing MCP Server** - FRD document parsing
- **Web Automation MCP Server** - Playwright automation

---

## Agents

### 1. Requirements Analysis Agent
- Parses FRD documents
- Extracts testable requirements
- Identifies acceptance criteria

### 2. Test Case Generation Agent
- Generates comprehensive test cases
- Creates test steps (Action, Data, Expected Result)
- Maps to existing test patterns

### 3. Test Execution Agent
- Runs Playwright/Cypress tests
- Analyzes test failures
- Suggests fixes

### 4. Jira Integration Agent
- Creates test issues in Jira
- Links to Test Plans
- Updates test status

### 5. Salesforce Integration Agent
- Fetches case details
- Maps cases to test requirements
- Updates case status

### 6. Web Automation Agent
- Performs web automation
- Captures screenshots
- Validates page content

---

## Integration with Existing Tools

### Unified Test Case Generator
- Extend HTML UI to include AI-generated test cases
- Add "Generate with AI" button
- Integrate with existing Flask proxy server

### Dell Web MCP Server
- Reuse existing Playwright MCP server
- Add additional tools for test execution
- Integrate with Test Execution Agent

### Xray Proxy Server
- Extract Jira utilities into shared library
- Use as template for Jira MCP Server
- Maintain backward compatibility

### Playwright Test Projects
- Integrate Test Execution Agent
- Add AI-powered failure analysis
- Auto-generate test reports

---

## Documentation

- [Agent Guide](docs/AGENT_GUIDE.md) - Detailed agent documentation
- [MCP Guide](docs/MCP_GUIDE.md) - MCP server documentation
- [API Reference](docs/API_REFERENCE.md) - API documentation
- [Discovery Report](../DISCOVERY_REPORT.md) - Environment analysis
- [Design Document](../AI_AGENT_DESIGN.md) - System design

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

### Starting MCP Servers

```bash
# Start Jira MCP Server
python src/mcp_servers/jira_mcp_server.py

# Start Salesforce MCP Server
python src/mcp_servers/salesforce_mcp_server.py

# Start Document Processing MCP Server
python src/mcp_servers/document_mcp_server.py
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

**Version:** 1.0
**Last Updated:** December 4, 2026
