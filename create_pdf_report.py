#!/usr/bin/env python
"""Generate PDF report using ReportLab"""
import re
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.colors import HexColor

def generate_pdf():
    """Generate PDF from markdown report"""
    
    # Read markdown
    md_path = Path('PROJECT_REPORT.md')
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create PDF
    output_path = Path('PROJECT_REPORT.pdf')
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=30
    )
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor('#4F46E5'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=HexColor('#4F46E5'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=HexColor('#06B6D4'),
        spaceAfter=10,
        spaceBefore=10
    )
    
    h3_style = ParagraphStyle(
        'H3',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=HexColor('#1E293B'),
        spaceAfter=8,
        spaceBefore=8
    )
    
    normal_style = ParagraphStyle(
        'Normal',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        spaceAfter=6
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        leftIndent=20,
        spaceAfter=4
    )
    
    # Build content
    story = []
    
    # Cover page
    story.append(Spacer(1, 150))
    story.append(Paragraph("NUTRIFACT", title_style))
    story.append(Spacer(1, 10))
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=HexColor('#06B6D4'),
        alignment=TA_CENTER,
        spaceAfter=20
    )
    story.append(Paragraph("Smart Health Advisor", subtitle_style))
    story.append(Spacer(1, 30))
    
    info_style = ParagraphStyle(
        'Info',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor('#666666'),
        alignment=TA_CENTER
    )
    story.append(Paragraph("Comprehensive Project Report", info_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Version 1.0 | April 2026", info_style))
    story.append(PageBreak())
    
    # Parse markdown content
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
        
        # Skip tables and separators
        if line_stripped.startswith('|') or line_stripped.startswith('---'):
            continue
        
        # Headers
        if line_stripped.startswith('# '):
            story.append(Paragraph(clean_text(line_stripped[2:]), h1_style))
            story.append(Spacer(1, 6))
            
        elif line_stripped.startswith('## '):
            story.append(Paragraph(clean_text(line_stripped[3:]), h2_style))
            story.append(Spacer(1, 4))
            
        elif line_stripped.startswith('### '):
            story.append(Paragraph(clean_text(line_stripped[4:]), h3_style))
            story.append(Spacer(1, 3))
            
        elif line_stripped.startswith('#### '):
            story.append(Paragraph(clean_text(line_stripped[5:]), h3_style))
            
        # Bullet points
        elif line_stripped.startswith('- ') or line_stripped.startswith('* '):
            text = clean_text(line_stripped[2:])
            story.append(Paragraph(f"• {text}", bullet_style))
            
        # Numbered lists
        elif re.match(r'^\d+\.\s', line_stripped):
            match = re.match(r'^(\d+)\.\s(.*)', line_stripped)
            if match:
                num, text = match.groups()
                story.append(Paragraph(f"{num}. {clean_text(text)}", bullet_style))
        
        # Regular content
        else:
            cleaned = clean_text(line_stripped)
            if cleaned:
                story.append(Paragraph(cleaned, normal_style))
    
    # Build PDF
    doc.build(story)
    
    print(f"✅ PDF report generated successfully!")
    print(f"   Location: {output_path.absolute()}")
    print(f"   Size: {output_path.stat().st_size / 1024:.1f} KB")

def clean_text(text):
    """Clean text for PDF"""
    # Remove markdown formatting
    text = re.sub(r'```[\s\S]*?```', '[Code Block]', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = re.sub(r'\*\*?|\_\_?', '', text)
    # Handle special chars
    text = text.replace('|', ' ')
    return text.strip()

if __name__ == '__main__':
    generate_pdf()
