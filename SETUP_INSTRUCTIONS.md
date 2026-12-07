# Setup Instructions for Team Members

Follow these steps to set up the FRD Test Case Generator on your machine.

---

## Step 1: Extract the Package

1. Download the `FRD-Test-Generator-Team.zip` file
2. Extract it to a location of your choice
3. Recommended: `C:\Users\[Username]\FRD-Test-Generator\`

---

## Step 2: Install Python Dependencies

1. Open Command Prompt (cmd) or PowerShell
2. Navigate to the web_interface folder:
   ```bash
   cd C:\Users\[Username]\FRD-Test-Generator\web_interface
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

**If you get permission errors:**
```bash
pip install --user -r requirements.txt
```

---

## Step 3: Create Project Folders

1. Navigate to the main folder:
   ```bash
   cd C:\Users\[Username]\FRD-Test-Generator
   ```
2. Create projects folder:
   ```bash
   mkdir projects
   ```
3. Create your first project folder:
   ```bash
   mkdir projects\Project-A
   mkdir projects\Project-A\FRD
   mkdir projects\Project-A\test_cases
   ```

---

## Step 4: Test the Tool

1. Double-click `start.bat` in the web_interface folder
2. Wait for the browser to open
3. You should see the FRD Test Case Generator interface
4. Close the browser when done
5. Press Ctrl+C in the terminal to stop the server

---

## Step 5: You're Ready!

Now you can:
- Upload FRD documents
- Generate test cases with Devin's help
- Import test cases to Jira

---

## Need Help?

**Contact:** Sriram Sridhar
**For:** Setup issues, questions, support

---

## System Requirements

- Windows 10 or 11
- Python 3.9 or higher
- Internet connection (for Devin AI)
- 100 MB free disk space

---

## Common Installation Issues

**Issue: Python not found**
- Solution: Install Python from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

**Issue: pip not found**
- Solution: Reinstall Python and check "Add Python to PATH"
- Or use: `python -m pip install -r requirements.txt`

**Issue: Port 5000 already in use**
- Solution: The tool will automatically try port 5001
- Or close other applications using port 5000

**Issue: Dependencies won't install**
- Solution: Use: `pip install --user -r requirements.txt`
- Or run Command Prompt as Administrator

---

## Verification

To verify the installation:

1. Open Command Prompt
2. Navigate to web_interface folder
3. Run: `python app.py`
4. Open browser to: http://localhost:5000
5. You should see the web interface

If you see the interface, installation is successful!

---

**Next:** See QUICK_REFERENCE.md for how to use the tool daily.
