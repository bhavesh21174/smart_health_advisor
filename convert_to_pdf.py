#!/usr/bin/env python
"""Convert Markdown report to PDF"""
import markdown
from weasyprint import HTML, CSS
from pathlib import Path

# Read markdown file
md_path = Path('PROJECT_REPORT.md')
with open(md_path, 'r', encoding='utf-8') as f:
    md_content = f.read()

# Convert markdown to HTML
html_body = markdown.markdown(
    md_content,
    extensions=['tables', 'fenced_code', 'toc']
)

# Create full HTML with styles
html_content = f'''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Nutrifact - Smart Health Advisor - Project Report</title>
    <style>
        @page {{
            size: A4;
            margin: 2cm;
            @top-center {{
                content: "Nutrifact - Smart Health Advisor";
                font-size: 10pt;
                color: #666;
            }}
            @bottom-center {{
                content: "Page " counter(page) " of " counter(pages);
                font-size: 10pt;
                color: #666;
            }}
        }}
        
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
        }}
        
        h1 {{
            color: #4F46E5;
            font-size: 24pt;
            border-bottom: 3px solid #4F46E5;
            padding-bottom: 10px;
            page-break-before: always;
        }}
        
        h1:first-of-type {{
            page-break-before: auto;
        }}
        
        h2 {{
            color: #06B6D4;
            font-size: 16pt;
            margin-top: 25px;
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 5px;
        }}
        
        h3 {{
            color: #1E293B;
            font-size: 13pt;
            margin-top: 20px;
        }}
        
        h4 {{
            color: #475569;
            font-size: 12pt;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            font-size: 10pt;
        }}
        
        th {{
            background-color: #4F46E5;
            color: white;
            padding: 8px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 6px 8px;
            border-bottom: 1px solid #e2e8f0;
        }}
        
        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        
        code {{
            background-color: #f1f5f9;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Consolas', monospace;
            font-size: 10pt;
        }}
        
        pre {{
            background-color: #1e293b;
            color: #e2e8f0;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
            font-size: 9pt;
            line-height: 1.4;
        }}
        
        blockquote {{
            border-left: 4px solid #4F46E5;
            padding-left: 15px;
            margin-left: 0;
            color: #475569;
            font-style: italic;
        }}
        
        hr {{
            border: none;
            border-top: 2px solid #e2e8f0;
            margin: 20px 0;
        }}
        
        ul, ol {{
            padding-left: 25px;
        }}
        
        li {{
            margin-bottom: 5px;
        }}
        
        .center {{
            text-align: center;
        }}
        
        strong {{
            color: #1E293B;
        }}
        
        em {{
            color: #64748B;
        }}
    </style>
</head>
<body>
    <div style="text-align: center; padding: 50px 0; page-break-after: always;">
        <h1 style="font-size: 32pt; color: #4F46E5; border: none; margin-bottom: 20px;">
            NUTRIFACT
        </h1>
        <h2 style="color: #06B6D4; font-size: 20pt; border: none;">
            Smart Health Advisor
        </h2>
        <p style="font-size: 14pt; color: #64748B; margin-top: 50px;">
            Comprehensive Project Report
        </p>
        <p style="font-size: 12pt; color: #94a3b8; margin-top: 20px;">
            Version 1.0 | April 2026
        </p>
        <div style="margin-top: 100px; padding: 20px; background: #f8fafc; border-radius: 10px;">
            <p style="font-size: 11pt; color: #475569;">
                <strong>Django Web Application</strong><br>
                AI-Powered Health Companion
            </p>
        </div>
    </div>
    
    {html_body}
</body>
</html>'''

# Generate PDF
output_path = Path('PROJECT_REPORT.pdf')
HTML(string=html_content).write_pdf(str(output_path))

print(f"✅ PDF report generated successfully: {output_path.absolute()}")
print(f"   Size: {output_path.stat().st_size / 1024:.1f} KB")
