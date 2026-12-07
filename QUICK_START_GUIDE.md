# FRD Test Case Generator - Quick Start Guide

This guide will help you set up and use the FRD Test Case Generator to automatically create test cases from your FRD documents.

---

## Step 1: Install OpenAI Python Library

First, you need to install the OpenAI library:

```bash
cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent
pip install openai
```

---

## Step 2: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the API key (it starts with `sk-...`)

⚠️ **Important:** Keep this key secure and don't share it!

---

## Step 3: Set Your API Key

You have two options:

### Option A: Set as Environment Variable (Recommended)

**Windows Command Prompt:**
```bash
set OPENAI_API_KEY=sk-your-actual-api-key-here
```

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY="sk-your-actual-api-key-here"
```

### Option B: Add to .env File

1. Open the `.env` file in the project folder
2. Add this line:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

---

## Step 4: Prepare Your FRD Document

Make sure your FRD document is in a readable format. The generator can work with:
- Plain text files (.txt)
- Word documents (you'll need to convert to text first)
- Any text content you paste directly

**Example FRD content:**
```
Functional Requirement: User Login

Requirement ID: REQ-001
Priority: High

Description:
Users should be able to log in to the system using their username and password.

Acceptance Criteria:
1. User can login with valid credentials
2. Invalid credentials show error message
3. Password field should mask input
4. User is redirected to dashboard after successful login
5. Session timeout after 30 minutes of inactivity

Business Rules:
- Username must be valid email address
- Password must be at least 8 characters
- Maximum 3 failed login attempts before account lockout
```

---

## Step 5: Run the Generator

### Option A: Generate from a File

```bash
cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent
python standalone_frd_test_generator.py --frd-file "FRD - Agent Smith Offer Page UX.docx" --output test_cases.csv
```

### Option B: Generate from Text

Create a text file with your FRD content, then:

```bash
python standalone_frd_test_generator.py --frd-file "my_frd.txt" --output test_cases.csv
```

### Option C: With Custom Parameters

```bash
python standalone_frd_test_generator.py --frd-file "FRD.docx" --environment-id "UAT-001" --repo-path "/tests/uat/offer_page" --output test_cases.csv
```

---

## Step 6: View the Generated Test Cases

After running the generator, open the `test_cases.csv` file in Excel or any text editor.

**Example output:**
```csv
Test Case ID,Summary,Action,Data,Expected Result,CRQ (Region),Environment (JET ID),Test Repository Path
TC_001,Verify user login with valid credentials,1. Enter valid username; 2. Enter valid password; 3. Click login,Req: REQ-001; Pre-req: User account exists; Role: Customer,User is redirected to dashboard,GLOBAL,UAT-001,/tests/uat/login
,Verify user login with invalid password,1. Enter valid username; 2. Enter invalid password; 3. Click login,Req: REQ-001; Pre-req: User account exists,Error message displayed,GLOBAL,UAT-001,/tests/uat/login
TC_002,Verify password field masks input,1. Enter password; 2. Verify characters are masked,Req: REQ-001; Pre-req: User account exists,Password characters are displayed as asterisks/dots,GLOBAL,UAT-001,/tests/uat/login
```

---

## Step 7: Import to Your Unified Test Case Generator

Once you have the CSV file, you can:
1. Open your Unified Test Case Generator HTML tool
2. Import the CSV file
3. Review and edit the test cases
4. Create them in Jira

---

## Troubleshooting

### Error: "OPENAI_API_KEY environment variable or api_key parameter is required"

**Solution:** Make sure you set your OpenAI API key (see Step 3)

### Error: "FRD file not found"

**Solution:** Make sure the file path is correct and the file exists in the current directory

### Error: "No usable requirement content provided"

**Solution:** Make sure your FRD document has enough content (at least 50 characters)

### Output is truncated

**Solution:** The generator will stop at the last complete row. You can continue by:
```bash
python standalone_frd_test_generator.py --frd-file "FRD.docx" --continue-from "TC_050" --output test_cases_continued.csv
```

---

## Advanced Usage

### Using Python Script

Create a Python script like this:

```python
from standalone_frd_test_generator import StandaloneFRDTestGenerator

# Initialize generator
generator = StandaloneFRDTestGenerator()

# Load FRD content
with open("FRD - Agent Smith Offer Page UX.docx", "r", encoding="utf-8") as f:
    frd_content = f.read()

# Generate test cases
csv_content = generator.generate_test_cases(
    frd_content=frd_content,
    environment_id="UAT-001",
    repo_path="/tests/uat/offer_page",
)

# Save to file
with open("test_cases.csv", "w", encoding="utf-8") as f:
    f.write(csv_content)

print("Test cases generated successfully!")
```

Run it:
```bash
python your_script.py
```

---

## Tips for Best Results

1. **Clear Requirements:** Make sure your FRD has clear acceptance criteria
2. **Requirement IDs:** Include requirement IDs (e.g., REQ-001) for better traceability
3. **Business Rules:** Include business rules and constraints
4. **User Roles:** Specify different user roles if applicable
5. **Preconditions:** Document any preconditions for test scenarios

---

## Cost Considerations

- OpenAI API charges per token used
- GPT-4 costs approximately $0.03 per 1K input tokens and $0.06 per 1K output tokens
- A typical FRD document might cost $0.10-$0.50 to process
- You can use GPT-3.5-turbo for lower cost (add `--model gpt-3.5-turbo`)

---

## Next Steps

1. ✅ Install OpenAI library
2. ✅ Get your API key
3. ✅ Set up environment variable
4. ✅ Prepare your FRD document
5. ✅ Run the generator
6. ✅ Review the output CSV
7. ✅ Import to your test case generator

---

**Need Help?** If you encounter any issues, check the troubleshooting section or review the main README.md file.
