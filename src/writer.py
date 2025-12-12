from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import re

def create_optimized_resume_text(parsed):
    name = parsed.get("name","PRATEEK SINHA")
    phone = parsed.get("phone","")
    email = parsed.get("email","")
    github = parsed.get("github","")
    skills = parsed.get("skills","Python, Selenium, BeautifulSoup, Pandas, NumPy, SQL, REST APIs, JSON, Git, Linux, Automation")

    lines = []
    lines.append(name)
    if phone or email:
        lines.append(f"{phone} | {email}")
    if github:
        lines.append(f"GitHub: {github}")
    lines.append("\nPROFESSIONAL SUMMARY\n")
    lines.append("Entry-level Python Developer with experience in automation, web scraping, and data workflows. Skilled in building reliable automation scripts and generating ATS-friendly resumes.")
    lines.append("\nTECHNICAL SKILLS\n")
    lines.append(skills)
    lines.append("\nPROJECTS\n")
    lines.append("Web Automation Script — Python, Selenium, BeautifulSoup, Pandas\n• Built a Selenium-based scraper for books.toscrape.com to extract title, price, availability and links.\n")
    lines.append("AI Resume Optimization Tool — Python, pdfplumber, NLP, ReportLab\n• Extracts text from PDFs, performs ATS scoring and generates optimized resumes in PDF.\n")
    lines.append("\nEDUCATION\n")
    lines.append(parsed.get("education","BCA, LNCT University, Bhopal | CGPA: 7.25"))
    return "\n".join(lines)

def save_text_as_pdf(text, filename):
    styles = getSampleStyleSheet()
    story = []
    for line in text.split("\n"):
        if not line.strip():
            story.append(Spacer(1,8))
            continue
        style = styles["Normal"]
        if re.match(r"^[A-Z ]{3,}$", line.strip()):
            style = styles["Heading3"]
        story.append(Paragraph(line.replace("&","&amp;"), style))
        story.append(Spacer(1,6))
    doc = SimpleDocTemplate(filename)
    doc.build(story)
    return filename
