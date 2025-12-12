# AI Resume Optimization Tool

This is a developer-ready VS Code project that provides:
- PDF resume text extraction (pdfplumber)
- Rule-based ATS scoring & keyword matching
- ATS-optimized resume generation (ReportLab)
- CLI interface to analyze & export resumes
- Unit tests

## Quickstart (VS Code)

1. Clone or unzip project.
2. Create virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Run example:
```bash
python -m src.app analyze --file path/to/resume.pdf
python -m src.app generate --file path/to/resume.pdf --out optimized_resume.pdf
```

4. Run tests:
```bash
pytest -q
```

## Project structure

```
ai-resume-tool/
├── src/
│   ├── __init__.py
│   ├── app.py            # CLI entrypoint
│   ├── ats.py            # ATS scoring logic
│   ├── pdf_extract.py    # PDF text extraction
│   └── writer.py         # Generate optimized resume PDF
├── tests/
│   └── test_ats.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Notes
- This project is for demo and learning. Do not upload sensitive documents on shared machines.
