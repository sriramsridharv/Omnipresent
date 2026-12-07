# Team Solution - FRD Test Case Generator

**For:** 6-20 team members
**Infrastructure:** Local machines (no server)
**Budget:** Free (no API costs)
**Solution:** Hybrid - Web Interface + Devin AI

---

## Overview

This solution allows your entire team to generate test cases from FRD documents without any costs or server infrastructure. Team members use a local web interface to upload FRDs, and Devin AI generates comprehensive test cases.

---

## Architecture

```
Team Member (Local Machine)
    ↓
Web Interface (Local)
    ↓
Share FRD with Devin (Chat)
    ↓
Devin AI Generates Test Cases
    ↓
Download CSV File
    ↓
Import to Jira
```

---

## Setup for Team Lead (Sriram)

### Step 1: Prepare Distribution Package

Create a zip file containing:
```
FRD-Test-Generator-Team/
├── web_interface/
│   ├── app.py
│   ├── templates/
│   ├── static/
│   ├── requirements.txt
│   ├── start.bat
│   └── .env.example
├── TEAM_GUIDE.md (this file)
├── QUICK_REFERENCE.pdf (one-page guide)
└── SETUP_INSTRUCTIONS.txt
```

### Step 2: Distribute to Team

**Options:**
- Share via Dell network drive
- Email the zip file
- Share via Teams/Slack
- Upload to internal file sharing system

### Step 3: Team Onboarding

Schedule a 30-minute team meeting to:
- Demonstrate the tool
- Walk through the process
- Answer questions
- Provide support contact

---

## Setup for Team Members

### Step 1: Receive Distribution Package

Team member receives the zip file and extracts it to a local folder:
```
C:\Users\[Username]\FRD-Test-Generator\
```

### Step 2: Install Dependencies

Open Command Prompt in the folder and run:
```bash
cd web_interface
pip install -r requirements.txt
```

### Step 3: Start the Web Interface

Double-click `start.bat`

The web interface will open at: http://localhost:5000

### Step 4: Organize Work

Create folder structure:
```
FRD-Test-Generator\
├── projects/
│   ├── Project-A/
│   │   ├── FRD/
│   │   └── test_cases/
│   ├── Project-B/
│   │   ├── FRD/
│   │   └── test_cases/
│   └── Project-C/
│       ├── FRD/
│       └── test_cases/
```

---

## Daily Workflow for Team Members

### For Each UAT Project:

1. **Receive FRD Document**
   - Save to: `projects\[Project]\FRD\`
   - Name it clearly: `FRD - [Project Name] - [Date].docx`

2. **Open Web Interface**
   - Double-click `start.bat`
   - Wait for browser to open

3. **Upload FRD**
   - Drag and drop FRD file to upload area
   - Or paste FRD content

4. **Configure**
   - Set Environment (JET ID): e.g., UAT-001
   - Set Repository Path: e.g., /tests/uat/offer_page

5. **Generate**
   - Click "Generate Test Cases"
   - This saves the FRD and provides instructions

6. **Share with Devin**
   - Copy the FRD content
   - Share in chat with Sriram: "Generate test cases from this FRD for [Project Name]"
   - Wait for Devin to generate test cases

7. **Receive Test Cases**
   - Devin returns CSV file content
   - Save to: `projects\[Project]\test_cases\test_cases_[project]_[date].csv`

8. **Import to Jira**
   - Use Unified Test Case Generator
   - Import CSV file
   - Create test issues

9. **Close Web Interface**
   - Close browser
   - Press Ctrl+C in terminal to stop server

---

## Team Communication Protocol

### When Sharing FRD with Devin:

**Template Message:**
```
Hi Sriram,

Please generate test cases from this FRD document for [Project Name].

Environment ID: UAT-001
Repository Path: /tests/uat/[feature]

[Paste FRD content here]

Thanks,
[Your Name]
```

### Devin's Response:
- Comprehensive test cases in CSV format
- Follows exact CSV specifications
- Includes Happy Path, Negative, Boundary/Edge cases
- Includes variations where applicable

---

## File Naming Conventions

### FRD Documents:
- Format: `FRD - [Project Name] - [Date].docx`
- Example: `FRD - Agent Smith Offer Page - 2026-12-07.docx`

### Test Case Files:
- Format: `test_cases_[project]_[date].csv`
- Example: `test_cases_agent_smith_20261207.csv`

### Project Folders:
- Format: `[Project Name]` (no spaces, use underscores)
- Example: `agent_smith_offer_page`

---

## Support and Troubleshooting

### Common Issues:

**Issue: Web interface won't start**
- Solution: Check if port 5000 is in use. Try running: `python app.py --port 5001`

**Issue: Dependencies won't install**
- Solution: Use: `pip install --user -r requirements.txt`

**Issue: Devin doesn't respond immediately**
- Solution: Devin may be busy with other tasks. Wait a few minutes and try again.

**Issue: Test cases not in correct format**
- Solution: Check with Sriram to verify format requirements

### Getting Help:

**Contact:** Sriram Sridhar
**For:**
- Tool setup issues
- Devin not responding
- Format questions
- General support

---

## Version Control (Optional)

If team wants to track changes:

### Option 1: Shared Network Drive
- Save all FRDs and test cases to shared drive
- Use folder naming conventions
- Include date stamps

### Option 2: GitHub Repository
- Create private repository on GitHub
- Add team members as collaborators
- Commit FRDs and test cases
- Track changes over time

---

## Performance Considerations

### Devin Response Time:
- Simple FRDs: 1-2 minutes
- Complex FRDs: 3-5 minutes
- Very large FRDs: 5-10 minutes

### Tips for Faster Response:
- Share FRD content directly (not file path)
- Be specific about project name and requirements
- Provide environment and repo path upfront
- Ask during off-peak hours if possible

### Queue Management:
- If multiple team members request simultaneously:
  - Devin processes requests in order
  - Be patient and wait your turn
  - Consider coordinating with team to avoid conflicts

---

## Quality Assurance

### Before Importing to Jira:

1. **Review Test Cases**
   - Check for completeness
   - Verify CSV format
   - Ensure all scenarios covered

2. **Validate with Requirements**
   - Cross-check with FRD acceptance criteria
   - Ensure no missing scenarios
   - Verify business rules are tested

3. **Get Peer Review (Optional)**
   - Have team member review test cases
   - Check for duplicates
   - Verify variations are correct

---

## Success Metrics

### Track These Metrics:

1. **Time Savings**
   - Manual generation time vs AI generation time
   - Target: 80% reduction in manual effort

2. **Test Coverage**
   - Number of test cases per FRD
   - Coverage of acceptance criteria
   - Target: 100% of scenarios covered

3. **Quality**
   - Defect rate in generated test cases
   - Peer review pass rate
   - Target: <5% defects

4. **Adoption**
   - Number of team members using tool
   - Frequency of use
   - Target: 100% team adoption

---

## Future Enhancements

### Phase 1: Improve Workflow
- [ ] Create shared folder structure template
- [ ] Add project tracking spreadsheet
- [ ] Create team dashboard

### Phase 2: Add More Features
- [ ] Batch FRD processing
- [ ] Test case preview before download
- [ ] Edit test cases in web interface

### Phase 3: Advanced Integration
- [ ] Direct Jira integration
- [ ] Direct Unified Test Case Generator integration
- [ ] Email notifications

### Phase 4: Team Collaboration
- [ ] Shared project database
- [ ] Team dashboard
- [ ] Usage analytics

---

## Security Considerations

### FRD Documents:
- May contain confidential information
- Don't commit to public repositories
- Use Dell internal file sharing only
- Delete after project completion if required

### Test Cases:
- May contain sensitive information
- Store securely
- Access only to authorized team members
- Follow Dell data classification policies

---

## Backup and Recovery

### Backup Strategy:

1. **Local Backups**
   - Team members back up their work folders
   - Weekly backup to network drive

2. **Central Backup (Optional)**
   - Sriram backs up all team FRDs and test cases
   - Monthly archive of completed projects

### Recovery:

If team member loses work:
- Retrieve from network drive backup
- Or request from Sriram's central backup
- Regenerate test cases from FRD (if FRD still available)

---

## Rollout Plan

### Week 1: Pilot with 2-3 Team Members
- Distribute package to pilot team
- Provide hands-on training
- Collect feedback
- Refine process

### Week 2: Roll Out to Full Team
- Distribute to all team members
- Conduct team training session
- Provide support
- Monitor usage

### Week 3: Optimization
- Collect feedback from all users
- Make improvements based on feedback
- Update documentation
- Finalize process

### Week 4: Full Adoption
- Team uses tool for all UAT projects
- Track metrics
- Continuous improvement

---

## Contact Information

**Tool Owner:** Sriram Sridhar
**Email:** [Your email]
**Slack/Teams:** [Your channel]

**For Support:**
- Tool setup issues
- Devin not responding
- Format questions
- General support

---

## Summary

This solution provides:
- ✅ Zero cost (no API fees)
- ✅ No server infrastructure needed
- ✅ Scalable to 6-20 team members
- ✅ High-quality test case generation
- ✅ Easy to use
- ✅ Minimal setup required

**Key Success Factor:** Clear communication between team members and Devin for test case generation.

---

**Version:** 1.0
**Last Updated:** December 7, 2026
**Created by:** Sriram Sridhar
