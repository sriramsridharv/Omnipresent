# FRD Test Case Generator - Quick Reference

**For Team Members** | Version 1.0

---

## Quick Start (3 Steps)

### 1. Start the Tool
- Navigate to: `C:\Users\[Username]\FRD-Test-Generator\web_interface`
- Double-click: `start.bat`
- Browser opens at: http://localhost:5000

### 2. Upload FRD
- Drag and drop your FRD file
- Or paste FRD content in the text box
- Set Environment ID (e.g., UAT-001)
- Set Repository Path (e.g., /tests/uat/offer_page)

### 3. Generate Test Cases
- Click "Generate Test Cases"
- Copy the FRD content
- Share with Sriram in chat: "Generate test cases from this FRD for [Project Name]"
- Receive CSV file from Devin
- Save and import to Jira

---

## File Locations

```
FRD-Test-Generator/
├── web_interface/          # Tool files
└── projects/              # Your work
    ├── Project-A/
    │   ├── FRD/           # Save FRDs here
    │   └── test_cases/    # Save CSVs here
    └── Project-B/
```

---

## Naming Conventions

**FRD Files:**
- `FRD - [Project Name] - [Date].docx`
- Example: `FRD - Agent Smith Offer Page - 2026-12-07.docx`

**Test Case Files:**
- `test_cases_[project]_[date].csv`
- Example: `test_cases_agent_smith_20261207.csv`

---

## Message Template for Devin

```
Hi Sriram,

Please generate test cases from this FRD document for [Project Name].

Environment ID: UAT-001
Repository Path: /tests/uat/[feature]

[Paste FRD content here]

Thanks,
[Your Name]
```

---

## Troubleshooting

**Tool won't start?**
- Check if port 5000 is in use
- Try: `python app.py --port 5001`

**Devin not responding?**
- Wait a few minutes
- Devin may be busy with other requests

**Wrong CSV format?**
- Contact Sriram for verification
- Check format requirements

---

## Support

**Contact:** Sriram Sridhar
**For:** Setup issues, Devin not responding, format questions

---

## Tips

- Organize your work in project folders
- Use clear naming conventions
- Share FRD content directly (not file path)
- Be specific about project name and requirements
- Review test cases before importing to Jira

---

**Need more help?** See TEAM_SOLUTION.md for detailed instructions.
