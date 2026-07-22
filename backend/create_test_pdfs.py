import os
import sys
import subprocess

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_and_import("reportlab")

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_pdf(filename, name, title, profile, experience, skills, languages):
    print(f"Creating PDF: {filename}...")
    c = canvas.Canvas(filename, pagesize=letter)

    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, 750, name)

    c.setFont("Helvetica", 14)
    c.setFillColorRGB(0.3, 0.3, 0.3)
    c.drawString(50, 725, title)
    c.line(50, 715, 550, 715)

    c.setFont("Helvetica-Bold", 12)
    c.setFillColorRGB(0, 0, 0)
    c.drawString(50, 690, "PROFILE / SUMMARY")
    c.setFont("Helvetica", 10)
    y = 670
    for line in profile.split("\n"):
        c.drawString(50, y, line)
        y -= 15

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "EXPERIENCE")
    c.line(50, y - 5, 550, y - 5)
    y -= 25

    c.setFont("Helvetica", 10)
    for line in experience.split("\n"):
        if not line.strip():
            y -= 5
            continue
        c.drawString(50, y, line)
        y -= 15

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "CORE SKILLS & TECHNOLOGIES")
    c.line(50, y - 5, 550, y - 5)
    y -= 25

    c.setFont("Helvetica", 10)
    for line in skills.split("\n"):
        c.drawString(50, y, line)
        y -= 15

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "LANGUAGES")
    c.line(50, y - 5, 550, y - 5)
    y -= 25

    c.setFont("Helvetica", 10)
    for line in languages.split("\n"):
        c.drawString(50, y, line)
        y -= 15

    c.save()

create_pdf(
    "Ahmet_Yilmaz.pdf",
    "AHMET YILMAZ",
    "Python & Backend Developer",
    "Motivated backend developer with 2+ years of experience specialized in building clean,\nmaintainable REST APIs using Python and modern web frameworks.",
    """Backend Developer - SoftTech A.S. (2024 - Present)
- Designed and built RESTful API microservices using Python and FastAPI.
- Wrote database migrations and optimized queries using PostgreSQL.
- Collaborated with frontend developers to integrate APIs.

Junior Backend Developer - CodeLabs (2023 - 2024)
- Assisted in developing Flask-based REST APIs.
- Wrote unit tests using pytest, improving test coverage by 20%.""",
    "- Python, FastAPI, Django, Flask, REST APIs\n- SQL, PostgreSQL, SQLite, SQLAlchemy\n- Git, GitHub, Unit Testing (pytest)",
    "- Turkish: Native\n- English: Upper-Intermediate (B2)"
)

create_pdf(
    "Zeynep_Kaya.pdf",
    "ZEYNEP KAYA",
    "Frontend Developer",
    "Creative frontend engineer with 3 years of experience crafting beautiful, responsive,\nand highly performant web applications using React and modern CSS systems.",
    """Frontend Engineer - PixelPerfect (2024 - Present)
- Built interactive and responsive user interfaces using React.js and TypeScript.
- State management implementation using Redux Toolkit and Zustand.
- Converted Figma pixel-perfect mockups into production-ready React code.

Web Developer - Creative Agency (2023 - 2024)
- Developed client websites using HTML, CSS, JavaScript, and Tailwind CSS.
- Optimized web pages for maximum loading speed and SEO ranking.""",
    "- JavaScript (ES6+), TypeScript, React.js, Redux Toolkit, Zustand\n- HTML5, CSS3, Tailwind CSS, Responsive Design, CSS Grid/Flexbox\n- Figma, Git, Version Control, Webpack, Vite",
    "- Turkish: Native\n- English: Fluent (C1)"
)

create_pdf(
    "Can_Demir.pdf",
    "CAN DEMIR",
    "DevOps & Infrastructure Engineer",
    "Experienced DevOps Engineer specializing in infrastructure automation, cloud migrations,\nand continuous integration/deployment pipeline optimization. Dedicated to scalability.",
    """DevOps Engineer - CloudScale A.S. (2024 - Present)
- Provisioned infrastructure on AWS using Terraform (IaC).
- Configured CI/CD automation pipelines using GitHub Actions and Jenkins.
- Containerized microservices with Docker and managed orchestrations via Kubernetes (EKS).

Cloud Architect Intern - NetOps (2023)
- Managed Linux system administrations and shell script automations.
- Monitored system performances using Prometheus and Grafana.""",
    "- Linux, Bash Shell Scripting, Git\n- AWS (EC2, S3, RDS, EKS), Cloud Computing\n- Docker, Kubernetes, Terraform, IaC\n- Jenkins, GitHub Actions, CI/CD Pipelines, Monitoring",
    "- Turkish: Native\n- English: Intermediate (B1)"
)

print("All sample PDFs created successfully!")
