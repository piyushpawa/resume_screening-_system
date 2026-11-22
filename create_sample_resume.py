"""
Script to generate sample PDF resumes for testing the AI Resume Screening System.
Run: python create_sample_resume.py
"""
import os

def create_pdf(filename, name, title, skills_list):
    content_stream = f"""BT
/F1 18 Tf
50 720 Td
({name} - {title}) Tj
/F1 12 Tf
0 -30 Td
(Summary: Motivated professional with experience in software development.) Tj
0 -25 Td
(Technical Skills: {', '.join(skills_list)}) Tj
0 -25 Td
(Projects: Built responsive web applications and database systems.) Tj
0 -25 Td
(Education: B.Tech in Computer Science and Engineering.) Tj
ET"""

    stream_len = len(content_stream.encode('latin1'))

    pdf_body = f"""%PDF-1.4
1 0 obj
<< /Type /Catalog /Pages 2 0 R >>
endobj
2 0 obj
<< /Type /Pages /Kids [3 0 R] /Count 1 >>
endobj
3 0 obj
<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>
endobj
4 0 obj
<< /Length {stream_len} >>
stream
{content_stream}
endstream
endobj
5 0 obj
<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>
endobj
xref
0 6
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
0000000244 00000 n 
0000000350 00000 n 
trailer
<< /Size 6 /Root 1 0 R >>
startxref
450
%%EOF"""

    with open(filename, 'wb') as f:
        f.write(pdf_body.encode('latin1'))
    print(f"Created sample resume: {filename}")

if __name__ == '__main__':
    # Sample 1: Has Python, HTML (Matches 2 out of Python, SQL, HTML => 66.67% => Rejected)
    create_pdf(
        "sample_resume_66pct.pdf",
        "John Doe",
        "Junior Developer",
        ["Python", "HTML", "CSS", "Git"]
    )

    # Sample 2: Has Python, SQL, HTML (Matches 3 out of Python, SQL, HTML => 100% => Shortlisted)
    create_pdf(
        "sample_resume_100pct.pdf",
        "Jane Smith",
        "Full Stack Engineer",
        ["Python", "SQL", "HTML", "JavaScript", "Flask"]
    )
