# 📄 AI-Powered Smart Document Generator Using NLP

## Overview

The **AI-Powered Smart Document Generator Using NLP** is a Flask-based web application that automatically generates professional documents from user input. It combines **Natural Language Processing (NLP)** with template-based document generation to produce well-structured documents that can be downloaded as **PDF** or **DOCX** files.

The system helps users save time by automating the creation of common documents while improving grammar and maintaining a professional writing style.

---

## Features

* 📄 Leave Letter Generator
* 📑 Resume Generator
* 📋 Report Generator
* 🏥 Medical Certificate Generator
* ✍️ Automatic Grammar Correction
* 📥 Download documents as PDF
* 📥 Download documents as DOCX
* 🌐 User-friendly Flask web interface

---

## NLP Techniques Used

* **Natural Language Generation (NLG):** Generates professional text from structured user input.
* **Template-Based Text Generation:** Inserts user information into predefined document templates.
* **Grammar Correction:** Uses `language_tool_python` to improve grammar, spelling, and sentence structure.
* **Keyword Processing:** Organizes user inputs (name, skills, education, reason, etc.) into the correct document sections.
* **Text Structuring:** Formats generated content into professional headings and paragraphs.

---

## Technology Stack

### Frontend

* HTML5
* CSS3

### Backend

* Python
* Flask

### NLP

* language_tool_python

### Document Generation

* python-docx
* reportlab

### Other Libraries

* os
* datetime

---

## Project Structure

```text
document_generator_nlp/
│
├── app.py
├── requirements.txt
├── generated_docs/
│
├── templates/
│   └── form.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/document-generator-nlp.git
```

### 2. Navigate to the project

```bash
cd document-generator-nlp
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```
http://127.0.0.1:5000
```

---

## How It Works

1. The user selects a document type.
2. The user enters the required information.
3. Flask receives the input from the web form.
4. NLP-based grammar correction improves the generated content.
5. A document template is populated with the processed information.
6. The final document is displayed and can be downloaded as PDF or DOCX.

---

## Modules Used

| Module               | Purpose                                     |
| -------------------- | ------------------------------------------- |
| Flask                | Web framework and routing                   |
| language_tool_python | Grammar correction and sentence enhancement |
| python-docx          | Generate Microsoft Word documents           |
| reportlab            | Generate PDF documents                      |
| os                   | File and folder management                  |
| datetime             | Automatically insert current dates          |

---

## Applications

* Educational Institutions
* HR Departments
* Business Organizations
* Students
* Professionals
* Hospitals and Clinics

---

## Future Enhancements

* AI-powered document generation using Transformer models
* Multi-language document generation
* Voice-to-document conversion
* User authentication
* Database integration
* Cloud storage
* AI resume optimization
* Document history and version management

---

## Advantages

* Saves time and effort
* Generates professional documents instantly
* Improves grammar automatically
* Easy-to-use web interface
* Supports multiple document types
* Practical application of NLP techniques

---

## Screenshots

Add screenshots of:

* Home Page
* Generated Document
* PDF Output
* DOCX Output

---

## Author

**Akhilesh Reddy Thirumala Reddy**

B.Tech – Computer Science & Engineering (AI & ML)
Mahatma Gandhi Institute of Technology (MGIT)

---

## License

This project is developed for educational and academic purposes. You are free to modify and extend it for learning and research.
