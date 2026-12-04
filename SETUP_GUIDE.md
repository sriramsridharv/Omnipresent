# Sriram's QA AI Agent - Setup and Usage Guide

**Version:** 1.0
**Date:** December 4, 2026

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Quick Start](#quick-start)
6. [Usage Examples](#usage-examples)
7. [Integration with Existing Tools](#integration-with-existing-tools)
8. [Troubleshooting](#troubleshooting)
9. [Next Steps](#next-steps)

---

## Overview

Sriram's QA AI Agent is a custom multi-agent AI coding system designed specifically for QA automation, test case generation, and enterprise testing. It leverages the awesome-ai-coding-agents framework (CrewAI) and is tailored to your existing work patterns.

**Key Features:**
- Requirements Analysis from FRD documents
- Automated Test Case Generation
- Test Execution with AI-powered failure analysis
- Jira/Xray Integration
- Salesforce/Jet Integration
- Web Automation with Playwright

---

## Prerequisites

### Required Software

- **Python 3.9 or higher**
  ```bash
  python --version
  ```

- **Node.js 18+** (for Playwright/Cypress)
  ```bash
  node --version
  ```

- **Git** (for version control)
  ```bash
  git --version
  ```

### Required Accounts

- **Jira Account** with Personal Access Token (PAT)
  - Go to https://jira.dell.com
  - Settings → Account security → Create API token

- **Salesforce Account** (optional, for Jet integration)
  - Salesforce CLI installed and authenticated
  - OAuth access token

### Optional Software

- **Salesforce CLI** (for Jet integration)
  ```bash
  npm install -g @salesforce/cli
  npx @salesforce/cli auth web login
  ```

---

## Installation

### Step 1: Navigate to Project Directory

```bash
cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Linux/Mac)
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

### Step 4: Configure Environment Variables

```bash
# Copy environment template
copy .env.example .env

# Edit .env with your credentials
notepad .env
```

Add your credentials to `.env`:

```bash
# AI/LLM Configuration
OPENAI_API_KEY=your_openai_api_key_here
DSX_API_KEY=your_dell_dsx_api_key_here
DSX_BASE_URL=https://aigateway-ke.dell.com
DSX_MODEL=gpt-4

# Jira Configuration
JIRA_BASE_URL=https://jira.dell.com
JIRA_PAT_TOKEN=your_jira_pat_token_here
JIRA_PROJECT_KEY=DTXUAT

# Salesforce Configuration (optional)
SF_INSTANCE_URL=https://jet-dell.my.salesforce.com
SF_ACCESS_TOKEN=your_salesforce_oauth_token_here
SF_USERNAME=your_username@dell.com.cops
```

### Step 5: Verify Installation

```bash
# Test Python imports
python -c "from src.utils import JiraClient, SalesforceClient; print('Imports successful')"

# Test CrewAI
python -c "import crewai; print('CrewAI version:', crewai.__version__)"
```

---

## Configuration

### Agent Configuration

Edit `config/agent_config.yaml` to customize agent behavior:

```yaml
agents:
  requirements_analyzer:
    model: "gpt-4"
    temperature: 0.3
    max_tokens: 2000

  test_generator:
    model: "gpt-4"
    temperature: 0.5
    max_tokens: 3000
```

### MCP Configuration

Edit `config/mcp_config.json` to configure MCP servers:

```json
{
  "mcpServers": {
    "jira-mcp": {
      "command": "python",
      "args": ["src/mcp_servers/jira_mcp_server.py"]
    }
  }
}
```

---

## Quick Start

### Example 1: Analyze FRD Document

```python
from src.agents import RequirementsAnalysisAgent
from src.utils import load_json

# Initialize agent
config = load_json("config/agent_config.yaml")
agent = RequirementsAnalysisAgent(config["agents"]["requirements_analyzer"])

# Analyze FRD document
result = agent.analyze_frd_document(
    document_path="FRD - Agent Smith Offer Page UX.docx"
)

print(result)
```

### Example 2: Generate Test Cases

```python
from src.agents import TestGenerationAgent

# Initialize agent
config = load_json("config/agent_config.yaml")
agent = TestGenerationAgent(config["agents"]["test_generator"])

# Generate test cases
requirements = [
    {
        "id": "REQ-001",
        "title": "User Login",
        "type": "functional",
        "acceptance_criteria": [
            "User can login with valid credentials",
            "Invalid credentials show error message"
        ],
        "priority": "high"
    }
]

result = agent.generate_test_cases(
    requirements=requirements,
    test_type="UAT"
)

print(result)
```

### Example 3: Create Jira Test Issues

```python
from src.utils import JiraClient

# Initialize Jira client
jira = JiraClient()

# Create test issue
result = jira.create_test_issue(
    summary="Verify user login with valid credentials",
    description="Test case for user login functionality",
    labels=["smoke", "authentication"],
    priority="High"
)

print(result)
```

---

## Usage Examples

### Complete FRD to Test Cases Pipeline

```python
from src.agents import RequirementsAnalysisAgent, TestGenerationAgent
from src.utils import JiraClient, load_json, save_json

# Load configuration
config = load_json("config/agent_config.yaml")

# Step 1: Analyze FRD document
req_agent = RequirementsAnalysisAgent(config["agents"]["requirements_analyzer"])
req_result = req_agent.analyze_frd_document("FRD - Agent Smith Offer Page UX.docx")

# Step 2: Generate test cases
test_agent = TestGenerationAgent(config["agents"]["test_generator"])
test_result = test_agent.generate_test_cases(
    requirements=req_result["requirements"],
    test_type="UAT"
)

# Step 3: Save test cases
save_json(test_result, "output/test_cases.json")

# Step 4: Create Jira issues
jira = JiraClient()
for test_case in test_result["test_cases"]:
    jira.create_test_issue(
        summary=test_case["summary"],
        description=test_case["action"],
        labels=test_case["labels"],
        priority=test_case["priority"]
    )

print("Pipeline completed successfully!")
```

### Query Salesforce Case Details

```python
from src.utils import SalesforceClient

# Initialize Salesforce client
sf = SalesforceClient()

# Get case details
result = sf.get_case_details(case_number="00012345")

print(result)
```

### Execute Playwright Tests

```python
from src.agents import WebAutomationAgent

# Initialize agent
agent = WebAutomationAgent()

# Navigate and test
result = agent.navigate_and_test(
    url="https://www.dell.com",
    test_steps=[
        {"action": "click", "selector": "#search-input"},
        {"action": "fill", "selector": "#search-input", "value": "laptop"},
        {"action": "click", "selector": "#search-button"}
    ]
)

print(result)
```

---

## Integration with Existing Tools

### Unified Test Case Generator

To integrate with your existing Unified Test Case Generator:

1. **Extend the HTML UI:**
   - Add "Generate with AI" button
   - Add AI configuration section
   - Display AI-generated test cases

2. **Extend the Flask Proxy Server:**
   - Add AI agent endpoints
   - Integrate with existing Jira/Salesforce logic

3. **Example Integration:**
   ```python
   # In xray_proxy_server.py
   from src.agents import TestGenerationAgent

   @app.route('/api/generate-test-cases-ai', methods=['POST'])
   def generate_test_cases_ai():
       data = request.json
       agent = TestGenerationAgent()
       result = agent.generate_test_cases(data['requirements'])
       return jsonify(result)
   ```

### Dell Web MCP Server

Your existing `dell-web-mcp/server.py` can be reused:

1. **Copy to new project:**
   ```bash
   cp dell-web-mcp/server.py sriram-qa-ai-agent/src/mcp_servers/web_automation_mcp_server.py
   ```

2. **Extend with additional tools:**
   - Add test execution tools
   - Add failure analysis tools

### Playwright Test Projects

Integrate with your existing `dts-uat-playwright-projects`:

1. **Add AI analysis to test reports:**
   ```python
   # In test helpers
   from src.agents import TestExecutionAgent

   def analyze_failure(error_message):
       agent = TestExecutionAgent()
       return agent.analyze_failure(error_message)
   ```

---

## Troubleshooting

### Issue: Import Errors

**Problem:** `ModuleNotFoundError: No module named 'src'`

**Solution:**
```bash
# Make sure you're in the project directory
cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent

# Add project to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"  # Linux/Mac
set PYTHONPATH=%PYTHONPATH%;%CD%  # Windows
```

### Issue: Jira Authentication Failed

**Problem:** `Error creating test issue: 401 Unauthorized`

**Solution:**
- Verify your Jira PAT token is correct
- Check that the token hasn't expired
- Ensure JIRA_BASE_URL is correct

### Issue: Salesforce Connection Failed

**Problem:** `Failed to initialize Salesforce connection`

**Solution:**
- Verify Salesforce CLI is installed: `sf --version`
- Authenticate: `npx @salesforce/cli auth web login`
- Check SF_ACCESS_TOKEN in .env

### Issue: MCP Server Not Starting

**Problem:** MCP server fails to start

**Solution:**
- Check if port is already in use
- Verify environment variables are set
- Check logs for detailed error messages

### Issue: LLM API Errors

**Problem:** OpenAI or DSX API errors

**Solution:**
- Verify API keys are correct
- Check API quota limits
- Ensure network connectivity to API endpoints

---

## Next Steps

### Phase 1: Foundation (Completed)
- ✅ Project structure created
- ✅ Shared utility library implemented
- ✅ Base agent classes created

### Phase 2: Core Agents (In Progress)
- ⏳ Complete Requirements Analysis Agent
- ⏳ Complete Test Generation Agent
- ⏳ Create Document Processing MCP Server

### Phase 3: Integration Agents (Pending)
- ⏳ Implement Jira Integration Agent
- ⏳ Implement Salesforce Integration Agent
- ⏳ Create Jira MCP Server
- ⏳ Create Salesforce MCP Server

### Phase 4: Execution Agent (Pending)
- ⏳ Implement Test Execution Agent
- ⏳ Integrate with existing Playwright tests
- ⏳ Create test execution pipeline

### Phase 5: Orchestration (Pending)
- ⏳ Implement QA Orchestrator (CrewAI crew)
- ⏳ Create end-to-end pipeline
- ⏳ Build UI for agent interaction

---

## Additional Resources

- [Discovery Report](../DISCOVERY_REPORT.md) - Environment analysis
- [Design Document](../AI_AGENT_DESIGN.md) - System design
- [Agent Guide](docs/AGENT_GUIDE.md) - Detailed agent documentation
- [MCP Guide](docs/MCP_GUIDE.md) - MCP server documentation
- [API Reference](docs/API_REFERENCE.md) - API documentation

---

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the logs in `logs/qa_ai_agent.log`
3. Contact Sriram Sridhar

---

**Last Updated:** December 4, 2026
