# 🤖 AI Resume Screening System (B.Tech Mini Project)

An automated, lightweight, and beginner-friendly web application to screen PDF resumes against required job skills, calculate compatibility percentage, and classify candidate status into **Shortlisted** or **Rejected**.

---

## 📁 Project Structure

```text
my creation/
├── app.py              # Main Flask backend application & routing logic
├── database.db         # SQLite database storing screened candidate records
├── requirements.txt    # Python dependencies (Flask, PyPDF2)
├── PROJECT_REPORT.md   # Complete academic project report
├── README.md           # Setup, installation, and project guide
├── static/
│   └── style.css       # Custom modern CSS styles and color palette
├── templates/
│   ├── index.html      # Home page (Upload resume, enter skills, history)
│   └── result.html     # Evaluation result scorecard (Score, status, skills breakdown)
└── uploads/
    └── .gitkeep        # Directory where candidate PDF resumes are saved
```

---

## 🛠️ Tech Stack

- **Backend**: Python Flask 3.0+
- **Database**: SQLite3 (built into Python standard library)
- **PDF Parser**: PyPDF2 / pypdf
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5.3 (via CDN) & Bootstrap Icons

---

## ⚙️ Installation & Running Guide

### Step 1: Open Terminal / Command Prompt
Navigate to the project folder:
```bash
cd "c:\Users\ASUS\OneDrive\Desktop\my creation"
```

### Step 2: (Optional but Recommended) Create a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Libraries
```bash
pip install -r requirements.txt
```
*(Dependencies: `Flask`, `PyPDF2`)*

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open in Web Browser
Open your browser and visit:
```text
http://127.0.0.1:5000/
```

---

## 💡 How It Works

1. **HR enters required skills**: e.g., `Python, SQL, HTML`
2. **Candidate uploads PDF resume**: e.g., `resume.pdf` (contains skills `Python`, `HTML`)
3. **Backend extracts text**: Uses `PyPDF2` to read all text in the PDF.
4. **Calculates Matching Percentage**:
   $$\text{Score} = \left(\frac{\text{Skills Found}}{\text{Total Skills Required}}\right) \times 100$$
   Example: 2 out of 3 skills found $\rightarrow$ **$66.67\%$**
5. **Classifies Candidate**:
   - $\ge 70\% \rightarrow$ **Shortlisted**
   - $< 70\% \rightarrow$ **Rejected**
6. **Saves to SQLite Database**: Record is stored in `candidates` table (`id`, `resume_name`, `matching_score`, `status`).

---

## 🎓 B.Tech Mini Project Viva Q&A

**Q1: Why did you choose SQLite over MySQL or PostgreSQL?**  
*Answer:* SQLite is serverless, zero-configuration, and integrated directly into Python's standard library. For a mini project and proof-of-concept, it provides fast, reliable relational storage without demanding database server configuration.

**Q2: How does the system handle text extraction from PDF files?**  
*Answer:* We utilize `PyPDF2.PdfReader` to iterate through pages of the uploaded PDF and extract text streams.

**Q3: How is the matching score computed?**  
*Answer:* The HR input is tokenized and deduplicated. We apply case-insensitive regular expressions with word boundary checks (`\b`) to search for each skill in the resume text, preventing false positive substring matches. The percentage is `(matched / total) * 100`.

**Q4: Can this be extended with Natural Language Processing (NLP)?**  
*Answer:* Yes, future upgrades can incorporate TF-IDF vectorization, cosine similarity, or spaCy/BERT named entity recognition (NER) to recognize synonymous terminology.
