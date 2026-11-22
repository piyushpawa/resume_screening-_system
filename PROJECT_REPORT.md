# B.TECH MINI PROJECT REPORT
## Title: AI Resume Screening System

---

### 1. ABSTRACT
In modern human resource (HR) management, recruitment teams receive hundreds or thousands of resumes for every job opening. Manually screening and filtering these resumes is labor-intensive, error-prone, and slow. The **AI Resume Screening System** is a lightweight, web-based automated application designed to streamline candidate evaluation. Developed using Python Flask, SQLite, and PyPDF2, the system parses uploaded PDF resumes, extracts text content, and matches candidate competencies against HR-defined job requirements. It computes a transparent matching score and automatically assigns qualification status (**Shortlisted** for scores $\ge 70\%$ and **Rejected** for scores $< 70\%$). All candidate records are stored in a relational SQLite database for auditable tracking. This project offers an efficient, beginner-friendly, and cost-effective solution tailored for small-to-medium enterprises and educational recruitment drives.

---

### 2. OBJECTIVES
The primary objectives of this project are:
1. **Automated Resume Parsing**: Eliminate manual resume reading by extracting textual data from PDF files using the PyPDF2 library.
2. **Skill-Based Matching Algorithm**: Implement keyword matching between the candidate's resume and job requirements provided by HR.
3. **Automated Candidate Categorization**: Classify candidates as *Shortlisted* or *Rejected* based on a predefined benchmark ($70\%$).
4. **Persistent Candidate Database**: Maintain a persistent history of evaluated resumes, matching scores, and statuses using SQLite.
5. **Responsive and Accessible UI**: Provide an intuitive web interface built on Bootstrap 5 without unnecessary complexity or user authentication overhead.

---

### 3. TECHNOLOGIES USED

| Component | Technology | Version / Tool | Purpose |
| :--- | :--- | :--- | :--- |
| **Backend Framework** | Python Flask | 3.0.x | Handles HTTP routing, business logic, file uploads, and template rendering. |
| **PDF Extraction** | PyPDF2 / pypdf | 3.0.x | Reads binary PDF streams and extracts textual content page-by-page. |
| **Database** | SQLite3 | Built-in | Embedded relational database engine storing candidate screening history. |
| **Frontend UI** | HTML5, CSS3, JS | Modern Web | Structure, presentation, and client-side interactions. |
| **CSS Framework** | Bootstrap 5 | 5.3.x (CDN) | Responsive grid, cards, badges, and clean UI components. |
| **Icons** | Bootstrap Icons | 1.11.x (CDN) | Modern visual indicators for scores, statuses, and file types. |

---

### 4. SYSTEM ARCHITECTURE & FLOW

```
+-----------------------------------------------------------+
|                        USER (HR)                          |
+-----------------------------------------------------------+
          |                                      ^
   Uploads PDF &                                 | Displays Score,
   Enters Job Skills                             | Matched/Missing Skills &
          |                                      | Status (Shortlisted/Rejected)
          v                                      |
+-----------------------------------------------------------+
|                   FLASK WEB SERVER (app.py)               |
+-----------------------------------------------------------+
   |                       |                       |
   | (1) Saves File        | (2) Parses Text       | (4) Records Candidate
   v                       v                       v
+---------------+   +----------------+   +-------------------+
| uploads/      |   | PyPDF2 Text    |   | SQLite Database   |
| (PDF Storage) |   | Extraction &   |   | (database.db)     |
|               |   | Matching Logic |   | Table: candidates |
+---------------+   +----------------+   +-------------------+
```

#### Detailed Workflow:
1. **Input Stage**: The HR user uploads a candidate's resume (`.pdf`) and enters job skills (e.g., `Python, SQL, HTML`).
2. **File Processing**: The Flask backend verifies file extension and safely saves it to the `uploads/` directory.
3. **Text Extraction**: PyPDF2 reads the PDF content and aggregates it into a single clean text string.
4. **Matching & Calculation**:
   - The required skills are normalized, tokenized, and deduplicated.
   - Case-insensitive regex matching checks each skill against the resume text.
   - Score is calculated using:
     $$\text{Matching Score} = \left( \frac{\text{Number of Matched Skills}}{\text{Total Required Skills}} \right) \times 100$$
5. **Decision Logic**:
   - If $\text{Matching Score} \ge 70\% \rightarrow$ **Shortlisted**
   - If $\text{Matching Score} < 70\% \rightarrow$ **Rejected**
6. **Persistence**: Record inserted into `candidates (resume_name, matching_score, status)`.
7. **Output Stage**: Results rendered on `result.html` highlighting matched vs missing skills, score badge, and status.

---

### 5. DATABASE DESIGN

#### Table Name: `candidates`
| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique identifier for each candidate record |
| `resume_name` | TEXT | NOT NULL | Stored PDF file name |
| `matching_score` | REAL | NOT NULL | Calculated percentage score (e.g., 66.67) |
| `status` | TEXT | NOT NULL | Qualification decision ('Shortlisted' / 'Rejected') |

---

### 6. SAMPLE SCREENSHOTS LAYOUT (ASCII / MOCKUP)

#### A. Home Screen (`/`)
```
+----------------------------------------------------------------------------------+
| [i] AI Resume Screening System                             [ B.Tech Mini Project ]|
+----------------------------------------------------------------------------------+
|                                                                                  |
|                        Automated Candidate Resume Evaluator                      |
|             Intelligently parse candidate resumes and calculate match scores.     |
|                                                                                  |
|  +-------------------------------------+  +-----------------------------------+  |
|  |       1. Upload Candidate Resume    |  |       2. Job Skills Required      |  |
|  |              [Cloud Icon]           |  |             [Checklist Icon]      |  |
|  | Select PDF: [ Choose File: cv.pdf ] |  | Skills: [ Python, SQL, HTML     ] |  |
|  +-------------------------------------+  +-----------------------------------+  |
|                                                                                  |
|                         [ Analyze & Screen Resume Button ]                       |
|                                                                                  |
|  =========================== CANDIDATE HISTORY ===============================   |
|  ID    Resume File               Matching Score    Status                        |
|  #1    john_doe_resume.pdf       66.67%            [ Rejected ]                  |
|  #2    sarah_developer.pdf       100.0%            [ Shortlisted ]               |
+----------------------------------------------------------------------------------+
```

#### B. Result Screen (`/analyze`)
```
+----------------------------------------------------------------------------------+
| [i] AI Resume Screening System                             [ <- Back to Home ]   |
+----------------------------------------------------------------------------------+
|                                                                                  |
|                             Resume Screening Result                              |
|                              File: john_doe_resume.pdf                           |
|                                                                                  |
|                                     /---------\                                  |
|                                    |   66.7%   |                                 |
|                                    |   SCORE   |                                 |
|                                     \---------/                                  |
|                                                                                  |
|                             [ Status: Rejected (< 70%) ]                         |
|                                                                                  |
|  +------------------------------------+  +------------------------------------+  |
|  | Matched Skills (2/3)               |  | Missing Skills (1/3)               |  |
|  |  [V] Python    [V] HTML            |  |  [X] SQL                           |  |
|  +------------------------------------+  +------------------------------------+  |
|                                                                                  |
|                            [ Screen Another Resume ]                             |
+----------------------------------------------------------------------------------+
```

---

### 7. CONCLUSION
The **AI Resume Screening System** accomplishes the core objectives of automated candidate evaluation. By combining Python Flask, PyPDF2, and SQLite, it removes human fatigue and bias in initial CV filtration, saves valuable HR working hours, and delivers accurate, explainable results. The project adheres to clean code standards and maintains a lightweight footprint under ~300 lines of total application code, making it an exemplary, easily explainable B.Tech Mini Project.

---

### 8. FUTURE ENHANCEMENTS
1. **Semantic NLP Matching**: Integrating TF-IDF, Word2Vec, or BERT embeddings to match synonymous skills (e.g., "ML" $\leftrightarrow$ "Machine Learning").
2. **Multi-Resume Batch Upload**: Allowing HR to upload ZIP or multiple PDF files at once and rank candidates in a leaderboard.
3. **Experience and Education Extraction**: Parsing years of work experience and degree qualifications using regular expressions or named entity recognition (NER).
