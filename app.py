import os
import re
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

# Support both PyPDF2 and modern pypdf
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader

app = Flask(__name__)
app.secret_key = 'btech-mini-project-secret-key'

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.db')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'pdf'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    """Connect to SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Create candidates table if it does not exist."""
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                resume_name TEXT NOT NULL,
                matching_score REAL NOT NULL,
                status TEXT NOT NULL
            )
        ''')
        conn.commit()

init_db()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(pdf_path):
    """Extract plain text from uploaded PDF resume."""
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + " "
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text.strip()

def analyze_resume(required_skills_text, resume_text):
    """Parse skills, match with resume text, and calculate percentage."""
    # Split by comma, semicolon or newline
    raw_skills = re.split(r'[,;\n]+', required_skills_text)
    required_skills = [s.strip() for s in raw_skills if s.strip()]

    # Deduplicate while preserving order
    seen = set()
    cleaned_skills = []
    for s in required_skills:
        if s.lower() not in seen:
            seen.add(s.lower())
            cleaned_skills.append(s)

    if not cleaned_skills:
        return [], [], 0, "Rejected"

    resume_text_lower = resume_text.lower()
    matched = []
    missing = []

    for skill in cleaned_skills:
        # Regex word boundary check for accurate keyword matching
        pattern = r'(?:\b|^)' + re.escape(skill.lower()) + r'(?:\b|$)'
        if re.search(pattern, resume_text_lower):
            matched.append(skill)
        else:
            missing.append(skill)

    score = round((len(matched) / len(cleaned_skills)) * 100, 2)
    status = "Shortlisted" if score >= 70 else "Rejected"
    return matched, missing, score, status

@app.route('/')
def index():
    """Home page with upload form and database history."""
    conn = get_db()
    candidates = conn.execute('SELECT * FROM candidates ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', candidates=candidates)

@app.route('/analyze', methods=['POST'])
def analyze():
    """Process uploaded resume and job description skills."""
    skills_input = request.form.get('skills', '').strip()
    file = request.files.get('resume')

    if not file or file.filename == '':
        flash("Please upload a resume file.", "danger")
        return redirect(url_for('index'))

    if not skills_input:
        flash("Please enter required job skills.", "danger")
        return redirect(url_for('index'))

    if not allowed_file(file.filename):
        flash("Only PDF resumes are supported.", "danger")
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    resume_text = extract_text_from_pdf(filepath)
    matched, missing, score, status = analyze_resume(skills_input, resume_text)

    # Save to SQLite Database
    conn = get_db()
    conn.execute(
        'INSERT INTO candidates (resume_name, matching_score, status) VALUES (?, ?, ?)',
        (filename, score, status)
    )
    conn.commit()
    conn.close()

    return render_template(
        'result.html',
        filename=filename,
        matched=matched,
        missing=missing,
        score=score,
        status=status,
        total_required=len(matched) + len(missing)
    )

@app.route('/delete/<int:candidate_id>', methods=['POST'])
def delete_candidate(candidate_id):
    """Delete a candidate record from the database and remove its file if unused."""
    conn = get_db()
    candidate = conn.execute('SELECT resume_name FROM candidates WHERE id = ?', (candidate_id,)).fetchone()
    if candidate:
        conn.execute('DELETE FROM candidates WHERE id = ?', (candidate_id,))
        conn.commit()
        remaining = conn.execute(
            'SELECT 1 FROM candidates WHERE resume_name = ?', (candidate['resume_name'],)
        ).fetchone()
        if not remaining:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], candidate['resume_name'])
            if os.path.exists(filepath):
                os.remove(filepath)
        flash("Candidate record deleted successfully.", "success")
    else:
        flash("Candidate record not found.", "warning")
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
