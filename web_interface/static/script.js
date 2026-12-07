// File upload handling
const fileInput = document.getElementById('fileInput');
const uploadArea = document.getElementById('uploadArea');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');

// Drag and drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

// File input change
fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

// Handle file selection
function handleFile(file) {
    const validExtensions = ['txt', 'docx', 'doc'];
    const fileExtension = file.name.split('.').pop().toLowerCase();
    
    if (!validExtensions.includes(fileExtension)) {
        showError('Invalid file type. Please upload .txt, .docx, or .doc files.');
        return;
    }
    
    fileName.textContent = file.name;
    uploadArea.classList.add('hidden');
    fileInfo.classList.remove('hidden');
    
    // Clear text area when file is uploaded
    document.getElementById('frdText').value = '';
}

// Clear file
function clearFile() {
    fileInput.value = '';
    fileName.textContent = '';
    uploadArea.classList.remove('hidden');
    fileInfo.classList.add('hidden');
}

// Clear text area when file is uploaded
document.getElementById('frdText').addEventListener('input', () => {
    if (document.getElementById('frdText').value) {
        clearFile();
    }
});

// Generate test cases
async function generateTestCases() {
    const frdText = document.getElementById('frdText').value;
    const environmentId = document.getElementById('environmentId').value;
    const repoPath = document.getElementById('repoPath').value;
    const file = fileInput.files[0];
    
    // Validation
    if (!file && !frdText) {
        showError('Please either upload a file or paste FRD content.');
        return;
    }
    
    if (frdText && frdText.length < 50) {
        showError('FRD content is too short. Please provide more detailed requirements.');
        return;
    }
    
    // Show loading
    document.getElementById('generateBtn').disabled = true;
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('result').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
    
    // Prepare form data
    const formData = new FormData();
    formData.append('environment_id', environmentId);
    formData.append('repo_path', repoPath);
    formData.append('frd_text', frdText);
    
    if (file) {
        formData.append('frd_file', file);
    }
    
    try {
        const response = await fetch('/generate', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        // Hide loading
        document.getElementById('loading').classList.add('hidden');
        document.getElementById('generateBtn').disabled = false;
        
        if (data.success) {
            showResult();
        } else {
            showError(data.error);
        }
    } catch (error) {
        document.getElementById('loading').classList.add('hidden');
        document.getElementById('generateBtn').disabled = false;
        showError('Error generating test cases. Please try again.');
        console.error(error);
    }
}

// Show result
function showResult() {
    document.getElementById('result').classList.remove('hidden');
}

// Show error
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('error').classList.remove('hidden');
}

// Download test cases
function downloadTestCases() {
    window.location.href = '/download/test_cases.csv';
}
