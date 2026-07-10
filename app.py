from flask import Flask, render_template, request, send_file
from docx import Document
from reportlab.pdfgen import canvas
import os
import datetime
import language_tool_python

app = Flask(__name__)

# Grammar correction
tool = language_tool_python.LanguageTool('en-US')

def polish_text(text):
    matches = tool.check(text)
    return language_tool_python.utils.correct(text, matches)

GENERATED_FOLDER = "generated_docs"
if not os.path.exists(GENERATED_FOLDER):
    os.makedirs(GENERATED_FOLDER)

# Utility: add one extra polish paragraph if too short
def ensure_min_length(text, min_words=200):
    words = text.split()
    if len(words) < min_words:
        extra = (
            " I would like to emphasize my sincere request and assure you "
            "that I will resume my duties with full dedication after the mentioned period. "
            "This document is intended to provide clarity and professionalism in communication. "
            "It reflects my commitment to maintaining transparency and responsibility."
        )
        text += extra
    return text

# Document generators
def generate_leave_letter(name, reason, days):
    text = f"""
Subject: Leave Application

Dear Sir/Madam,

I, {name}, am writing to formally request leave for {days} day(s) due to {reason}.
I have considered my responsibilities and ensured that pending tasks will be managed appropriately.

I kindly request your approval. I assure you that upon my return, I will resume my duties with renewed energy.

Thank you for your understanding.

Yours faithfully,
{name}
"""
    return ensure_min_length(text)

def generate_resume(name, skills, education):
    text = f"""
RESUME

{name}

Education:
{education}

Skills:
{skills}

Career Objective:
To obtain a challenging position where I can apply my skills and grow professionally.
"""
    return ensure_min_length(text)

def generate_report(name, title, content):
    text = f"""
REPORT

Prepared by: {name}

Title: {title}

Introduction:
{content}

Conclusion:
This report was generated using the AI Document Generator System.
"""
    return ensure_min_length(text)

def generate_medical_certificate(patient_name, age, diagnosis, doctor_name, days, date):
    text = f"""
MEDICAL CERTIFICATE

This is to certify that Mr./Ms. {patient_name}, aged {age}, has been examined and found to be suffering from {diagnosis}.
Rest for {days} day(s) has been advised.

Doctor: {doctor_name}
Date: {date}
"""
    return ensure_min_length(text)

@app.route('/')
def home():
    return render_template("form.html")

@app.route('/generate', methods=['POST'])
def generate():
    doc_type = request.form['doc_type']
    output = ""

    if doc_type == "leave":
        output = generate_leave_letter(
            request.form.get('name', ''),
            request.form.get('reason', ''),
            request.form.get('days', '')
        )
    elif doc_type == "resume":
        output = generate_resume(
            request.form.get('name', ''),
            request.form.get('skills', ''),
            request.form.get('education', '')
        )
    elif doc_type == "report":
        output = generate_report(
            request.form.get('name', ''),
            request.form.get('title', ''),
            request.form.get('content', '')
        )
    elif doc_type == "medical":
        output = generate_medical_certificate(
            request.form.get('patient_name', ''),
            request.form.get('age', ''),
            request.form.get('diagnosis', ''),
            request.form.get('doctor_name', ''),
            request.form.get('days', ''),
            request.form.get('date', str(datetime.date.today()))
        )

    output = polish_text(output)
    return render_template("form.html", output=output)

@app.route('/download_docx', methods=['POST'])
def download_docx():
    content = request.form['content']
    document = Document()
    document.add_paragraph(content)
    path = os.path.join(GENERATED_FOLDER, "generated_document.docx")
    document.save(path)
    return send_file(path, as_attachment=True)

@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    content = request.form['content']
    path = os.path.join(GENERATED_FOLDER, "generated_document.pdf")
    c = canvas.Canvas(path)
    text = c.beginText(40, 800)
    for line in content.split('\n'):
        text.textLine(line)
    c.drawText(text)
    c.save()
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
