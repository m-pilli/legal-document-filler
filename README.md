# 📄 Legal Document Filler

A modern web application that automates the process of filling in document templates. Upload your .docx templates with placeholders, fill in the values through an intuitive interface, and download your completed documents instantly.

## 🌐 Live Demo

**🚀 [Try the app now!](https://legal-document-fillerr.vercel.app/)**

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/m-pilli/legal-document-filler)

## ✨ Features

- **Smart Placeholder Detection**: Automatically identifies placeholders in your documents using various formats:
  - `{{variable}}` - Double curly braces
  - `{variable}` - Single curly braces
  - `[variable]` - Square brackets
  - `<variable>` - Angle brackets

- **Intelligent Form Generation**: Creates dynamic forms with auto-detected field types:
  - Email fields for email-related placeholders
  - Date pickers for date-related placeholders
  - Text areas for descriptions, addresses, and notes
  - Standard text inputs for other fields

- **Document & Table Support**: Processes both paragraphs and tables within your documents

- **Modern UI**: Beautiful, gradient-styled interface with:
  - Drag-and-drop file upload
  - Responsive design
  - Smooth animations
  - Real-time status updates

- **Instant Download**: Generate and download completed documents with one click

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- pip (Python package manager)

### Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. The application is now ready to use!

## 📖 How to Use

1. **Prepare Your Template**:
   - Create a Word document (.docx) with placeholders
   - Use any of these formats: `{{name}}`, `{email}`, `[date]`, `<company>`

2. **Upload Template**:
   - Click the upload area or drag and drop your .docx file
   - The app will automatically detect all placeholders

3. **Fill in Values**:
   - Enter values for each detected placeholder in the generated form
   - All fields are required

4. **Generate Document**:
   - Click "Generate Document" to create your filled document
   - The completed document will download automatically

5. **Start Over**:
   - Click "Start Over" to upload a new template

## 📁 Project Structure

```
.
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── Procfile               # Heroku deployment configuration
├── runtime.txt            # Python runtime version
├── templates/
│   └── index.html         # Frontend UI
├── sample_templates/
│   └── sample_employment_agreement.docx
└── uploads/               # Temporary storage for uploaded files
```

## 🔧 Technical Details

### Backend (Flask)
- **Framework**: Flask 3.0.0
- **Document Processing**: python-docx 1.1.0
- **Production Server**: gunicorn 21.2.0

### Key Functions
- `extract_placeholders()`: Detects placeholders using regex patterns
- `extract_document_structure()`: Analyzes document and returns structure with placeholders
- `fill_document()`: Replaces placeholders with user-provided values

### API Endpoints
- `GET /`: Serves the main application page
- `POST /upload`: Handles document upload and placeholder extraction
- `POST /generate`: Generates filled document and returns it for download

## 🌐 Deployment

### Deploy to Vercel (Recommended)

1. **Push to GitHub** (see instructions below)

2. **Deploy to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your GitHub repository
   - Vercel will auto-detect the configuration from `vercel.json`
   - Click "Deploy"
   - Your app will be live at `your-app.vercel.app`

### Deploy to Heroku

1. The `Procfile` specifies the web server configuration
2. `runtime.txt` specifies the Python version
3. All dependencies are listed in `requirements.txt`

```bash
heroku create your-app-name
git push heroku main
```

## 📤 Upload to GitHub

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Legal Document Filler app"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git branch -M main
git push -u origin main
```

## 📝 Example Template

Create a Word document with content like:

```
EMPLOYMENT AGREEMENT

This agreement is made between {{Company Name}} and {{Employee Name}}.

Start Date: {Start Date}
Position: [Job Title]
Salary: <Annual Salary>

Employee Email: {{Employee Email}}
```

The app will detect all 5 placeholders and create appropriate input fields.

## 🔒 Security Notes

- Maximum file size is limited to 16MB
- Only .docx files are accepted
- Uploaded files are stored temporarily in the `uploads/` folder

## 🛠️ Future Enhancements

- Support for multiple file formats (PDF, ODT)
- Template library with pre-made templates
- Batch processing for multiple documents
- Save and reuse form data
- User authentication and template management

## 📄 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Made with ❤️ for automating document workflows**

