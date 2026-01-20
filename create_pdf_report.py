#!/usr/bin/env python3
"""
PDF Report Generator for UIDAI Hackathon 2026
Converts markdown report to professional PDF format
"""

import os
import subprocess
from pathlib import Path

def create_pdf_report():
    """Create PDF report from markdown"""
    print("🏆 CREATING PROFESSIONAL PDF REPORT...")
    print("=" * 50)
    
    # Check if pandoc is available
    try:
        subprocess.run(["pandoc", "--version"], capture_output=True, check=True)
        print("✅ Pandoc found - creating PDF...")
        
        # Convert markdown to PDF
        cmd = [
            "pandoc",
            "submission/PROJECT_REPORT.md",
            "-o", "submission/PROJECT_REPORT.pdf",
            "--pdf-engine=xelatex",
            "--toc",
            "--number-sections",
            "-V", "geometry:margin=1in",
            "-V", "fontsize=11pt"
        ]
        
        subprocess.run(cmd, check=True)
        print("✅ PDF report created successfully!")
        
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  Pandoc not found - creating HTML version...")
        
        # Create HTML version as fallback
        with open("submission/PROJECT_REPORT.md", "r", encoding="utf-8") as f:
            content = f.read()
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>UIDAI Hackathon 2026 - Project Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                h1 {{ color: #2c3e50; }}
                h2 {{ color: #34495e; }}
                pre {{ background: #f8f9fa; padding: 15px; }}
            </style>
        </head>
        <body>
        <pre>{content}</pre>
        </body>
        </html>
        """
        
        with open("submission/PROJECT_REPORT.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print("✅ HTML report created as fallback!")
    
    print("\n🎯 SUBMISSION FILES READY:")
    print("  📋 IDEA_CONCEPT.txt (1000 chars)")
    print("  📊 PROJECT_DESCRIPTION.txt (2000 chars)")
    print("  📄 PROJECT_REPORT.pdf/html (Complete report)")
    print("\n🏆 READY FOR HACKATHON SUBMISSION!")

if __name__ == "__main__":
    create_pdf_report()