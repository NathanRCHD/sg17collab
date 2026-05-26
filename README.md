# sg17collab

Collaboration projects for technical standards development under ITU-T Study Group 17 "Security".

## Projects

### auto-doc-latex

Automated LaTeX report generation for ITU-T meetings. This tool scrapes ITU website data and generates standardized LaTeX documents for Working Party and Question reports.

**Features:**
- Automated data collection from ITU-T website
- LaTeX template generation for official ITU reports
- **NEW: Web interface** for easy report generation without command-line
- Support for both Working Party and Question reports

**Quick Start:**

#### Method 1: Web Interface (Recommended)
```bash
cd auto-doc-latex/web-app
pip install -r requirements.txt
python app.py
```
Then open http://localhost:5000 in your browser.

See [web-app/USAGE.md](auto-doc-latex/web-app/USAGE.md) for detailed instructions.

#### Method 2: Command Line
```bash
cd auto-doc-latex/scripts-new
python generate_wp_report.py config.json
```

**Documentation:**
- Web interface: [web-app/README.md](auto-doc-latex/web-app/README.md)
- User guide: [web-app/USAGE.md](auto-doc-latex/web-app/USAGE.md)
- Project status: [web-app/PROJECT_STATUS.md](auto-doc-latex/web-app/PROJECT_STATUS.md)
