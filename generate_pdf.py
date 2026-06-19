#!/usr/bin/env python
"""Convert Markdown report to PDF using FPDF2 - Fixed Version"""
import re
from pathlib import Path
from fpdf import FPDF

class PDFReport(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        if self.page_no() > 1:
            self.set_font('Arial', 'I', 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, 'Nutrifact - Smart Health Advisor', ln=True, align='C')
        
    def footer(self):
        self.set_y(-12)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

def clean_text(text):
    """Clean text for PDF output"""
    text = re.sub(r'```[\s\S]*?```', '[Code Block]', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = re.sub(r'\*\*?|\_\_?', '', text)
    text = text.replace('✓', 'Y').replace('→', '->').replace('—', '-')
    text = text.replace('|', ' ')
    return text.strip()

def generate_pdf():
    """Generate PDF from markdown"""
    md_path = Path('PROJECT_REPORT.md')
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    pdf = PDFReport()
    
    # Cover page
    pdf.add_page()
    pdf.set_font('Arial', 'B', 28)
    pdf.set_text_color(79, 70, 229)
    pdf.ln(50)
    pdf.cell(0, 15, 'NUTRIFACT', ln=True, align='C')
    
    pdf.set_font('Arial', 'B', 16)
    pdf.set_text_color(6, 182, 212)
    pdf.cell(0, 10, 'Smart Health Advisor', ln=True, align='C')
    
    pdf.set_font('Arial', '', 12)
    pdf.set_text_color(100, 100, 100)
    pdf.ln(15)
    pdf.cell(0, 8, 'Comprehensive Project Report', ln=True, align='C')
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(150, 150, 150)
    pdf.ln(8)
    pdf.cell(0, 6, 'Version 1.0 | April 2026', ln=True, align='C')
    
    # Parse content
    lines = md_content.split('\n')
    skip_until_header = True
    
    for line in lines:
        line_stripped = line.strip()
        
        if skip_until_header:
            if line_stripped.startswith('# '):
                skip_until_header = False
            else:
                continue
        
        if not line_stripped:
            continue
            
        # H1
        if line_stripped.startswith('# '):
            pdf.add_page()
            pdf.set_font('Arial', 'B', 16)
            pdf.set_text_color(79, 70, 229)
            text = clean_text(line_stripped[2:])
            pdf.cell(0, 12, text, ln=True)
            pdf.ln(3)
            
        # H2
        elif line_stripped.startswith('## '):
            pdf.set_font('Arial', 'B', 13)
            pdf.set_text_color(6, 182, 212)
            pdf.ln(4)
            text = clean_text(line_stripped[3:])
            pdf.cell(0, 10, text, ln=True)
            pdf.ln(2)
            
        # H3
        elif line_stripped.startswith('### '):
            pdf.set_font('Arial', 'B', 11)
            pdf.set_text_color(30, 41, 59)
            pdf.ln(3)
            text = clean_text(line_stripped[4:])
            pdf.cell(0, 8, text, ln=True)
            
        # H4
        elif line_stripped.startswith('#### '):
            pdf.set_font('Arial', 'B', 10)
            pdf.set_text_color(71, 85, 105)
            pdf.ln(2)
            text = clean_text(line_stripped[5:])
            pdf.cell(0, 7, text, ln=True)
            
        # Skip tables and horizontal rules
        elif line_stripped.startswith('|') or line_stripped.startswith('---'):
            continue
            
        # Content
        else:
            cleaned = clean_text(line_stripped)
            if cleaned:
                pdf.set_font('Arial', '', 9)
                pdf.set_text_color(50, 50, 50)
                
                # Bullet points
                if cleaned.startswith('- ') or cleaned.startswith('* '):
                    pdf.cell(5, 5, '', ln=0)
                    pdf.set_font('Arial', '', 9)
                    pdf.cell(3, 5, '-', ln=0)
                    pdf.set_x(pdf.get_x() + 2)
                    text = cleaned[2:]
                    pdf.multi_cell(0, 5, text)
                # Numbered lists
                elif re.match(r'^\d+\.\s', cleaned):
                    match = re.match(r'^(\d+)\.\s(.*)', cleaned)
                    if match:
                        num, text = match.groups()
                        pdf.cell(5, 5, '', ln=0)
                        pdf.set_font('Arial', 'B', 9)
                        pdf.cell(10, 5, num + '.', ln=0)
                        pdf.set_font('Arial', '', 9)
                        pdf.multi_cell(0, 5, text)
                else:
                    pdf.multi_cell(0, 5, cleaned)
    
    # Save
    output_path = Path('PROJECT_REPORT.pdf')
    pdf.output(str(output_path))
    
    print(f"PDF report generated successfully!")
    print(f"   Location: {output_path.absolute()}")
    print(f"   Size: {output_path.stat().st_size / 1024:.1f} KB")
    print(f"   Pages: {pdf.page_no()}")

if __name__ == '__main__':
    generate_pdf()
