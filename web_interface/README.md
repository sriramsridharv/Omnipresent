# FRD Test Case Generator - Web Interface

A browser-based tool for generating test cases from FRD documents. Team members can upload FRD files or paste content and get test cases generated automatically in CSV format.

---

## Features

- **Browser-based interface** - No installation required for team members
- **File upload** - Support for .txt, .docx, .doc files
- **Text paste** - Paste FRD content directly
- **Custom configuration** - Set environment ID and repository path
- **CSV download** - Download generated test cases in standard format
- **Modern UI** - Clean, responsive design

---

## Quick Start

### Option 1: Using the Batch Script (Windows)

1. Navigate to the web_interface folder:
   ```bash
   cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent\web_interface
   ```

2. Double-click `start.bat`

3. The web interface will open at: http://localhost:5000

### Option 2: Manual Setup

1. Navigate to the web_interface folder:
   ```bash
   cd C:\Users\Sriram_Sridhar1\sriram-qa-ai-agent\web_interface
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the server:
   ```bash
   python app.py
   ```

5. Open browser to: http://localhost:5000

---

## How to Use

### Step 1: Upload FRD Document

- Drag and drop your FRD file to the upload area
- Or click "Browse Files" to select a file
- Supported formats: .txt, .docx, .doc

### Step 2: Or Paste FRD Content

- Paste your FRD content directly into the text area
- This is useful if you have text already copied

### Step 3: Configure

- Set Environment (JET ID): e.g., UAT-001
- Set Test Repository Path: e.g., /tests/uat/offer_page

### Step 4: Generate

- Click "Generate Test Cases"
- Wait for generation to complete
- Download the CSV file

### Step 5: Import to Jira

- Use your Unified Test Case Generator
- Import the CSV file
- Create test issues in Jira

---

## Current Limitations

**Important:** The current version has a placeholder AI integration. To make it fully functional with AI generation, you have two options:

### Option A: Use Devin for Generation (Recommended)

**Process:**
1. Team member uses web interface to upload FRD
2. Web interface saves FRD content
3. Team member shares FRD with Sriram
4. Sriram asks Devin to generate test cases
5. Devin returns CSV file
6. Team member downloads and uses it

**Benefits:**
- No API costs
- No API key management
- Consistent quality
- Easy to implement

### Option B: Integrate AI API

**To add AI integration:**

1. Get API key (Claude or OpenAI)
2. Add to `.env` file in web_interface folder
3. Update `app.py` to call AI API instead of placeholder
4. Restart server

**I can help you implement this if needed.**

---

## Project Structure

```
web_interface/
├── app.py                  # Flask application
├── requirements.txt         # Python dependencies
├── start.bat               # Windows batch script to start
├── templates/
│   └── index.html          # Main web page
└── static/
    ├── style.css           # Styles
    └── script.js           # JavaScript functionality
```

---

## Deployment Options

### Option 1: Local Development (Current)

- Run on individual machines
- Good for testing
- Not ideal for team sharing

### Option 2: Internal Server (Recommended for Team)

**Setup:**
1. Deploy to a Dell internal server
2. Team members access via browser
3. Single instance for entire team

**Benefits:**
- Centralized access
- Easier maintenance
- Consistent experience

### Option 3: Docker Container

**Setup:**
1. Create Dockerfile
2. Build container
3. Deploy to Docker registry
4. Run on any server

**Benefits:**
- Portable
- Consistent environment
- Easy deployment

---

## Team Deployment

### For Team Members

**To use the web interface:**

1. **Access the URL** (e.g., http://your-server:5000)
2. **Upload or paste FRD content**
3. **Configure environment and repo path**
4. **Generate test cases**
5. **Download CSV**

**No installation required!**

### For Administrator (Sriram)

**To deploy for team:**

1. **Choose deployment option** (local server, Docker, etc.)
2. **Set up the server**
3. **Share the URL with team**
4. **Monitor usage and logs**
5. **Update as needed**

---

## Troubleshooting

### Issue: Server won't start

**Solution:**
- Check if port 5000 is already in use
- Try a different port: `python app.py --port 5001`
- Check firewall settings

### Issue: File upload fails

**Solution:**
- Check file size (max 16MB)
- Check file format (.txt, .docx, .doc only)
- Check network connection

### Issue: Generation fails

**Solution:**
- Check FRD content length (must be > 50 characters)
- Check server logs in `logs/web_interface.log`
- Verify Flask is running

### Issue: Download fails

**Solution:**
- Check if file was generated
- Check browser download settings
- Try again

---

## Future Enhancements

### Phase 1: AI Integration

- [ ] Integrate Claude API
- [ ] Integrate OpenAI API
- [ ] Add API key management
- [ ] Add usage tracking

### Phase 2: Advanced Features

- [ ] Batch processing (multiple FRDs)
- [ ] Test case preview
- [ ] Edit test cases before download
- [ ] Save/load configurations

### Phase 3: Team Features

- [ ] User authentication
- [ ] Usage analytics
- [ ] Project management
- [ ] Version history

### Phase 4: Integration

- [ ] Direct Jira integration
- [ ] Direct Unified Test Case Generator integration
- [ ] Email notifications
- [ ] API for programmatic access

---

## Support

For issues or questions:
- Contact Sriram Sridhar
- Check logs in `logs/web_interface.log`
- Review troubleshooting section

---

## License

Internal use only. Dell Technologies.

---

**Version:** 1.0
**Last Updated:** December 7, 2026
