#!/usr/bin/env python3
"""
PDF Generation Script with Emoji Support
This script converts markdown to PDF with proper emoji rendering
"""

import os
import sys
import subprocess
import tempfile
import shutil
import base64

def check_chrome():
    """Check if Chrome/Chromium is available for PDF generation"""
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe"),
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            return path
    
    # Try which/where command
    try:
        result = subprocess.run(
            ["where", "chrome.exe"] if os.name == 'nt' else ["which", "google-chrome"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            return result.stdout.strip().split('\n')[0]
    except:
        pass
    
    return None

def embed_logo_as_base64(logo_path):
    """Convert logo to base64 data URI"""
    try:
        with open(logo_path, 'rb') as f:
            logo_data = f.read()
            logo_base64 = base64.b64encode(logo_data).decode('utf-8')
            return f"data:image/png;base64,{logo_base64}"
    except Exception as e:
        print(f"Warning: Could not load logo: {e}")
        return ""

def inject_header_into_html(html_file, logo_path):
    """Inject header with embedded logo into HTML"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # Get logo as base64
        logo_data_uri = embed_logo_as_base64(logo_path)
        
        # Create header HTML
        header_html = f'''
<div style="position: fixed; top: 0; left: 0; right: 0; background: white; z-index: 1000; padding: 10px 20px; border-bottom: 2px solid #3498db;">
    <div style="display: flex; align-items: center; gap: 12px;">
        <img src="{logo_data_uri}" style="height: 35px; width: auto;" alt="Logo">
        <span style="font-weight: 600; color: #2c3e50; flex: 1;">Full Developer Installation Stack - Architecture Documentation</span>
    </div>
</div>
<div style="height: 70px;"></div>
'''
        
        # Inject header after <body> tag
        html_content = html_content.replace('<body>', f'<body>{header_html}', 1)
        
        # Add footer page numbering styles
        footer_style = '''
<style>
@media print {
    @page {
        margin-top: 80px;
        margin-bottom: 60px;
        margin-left: 20mm;
        margin-right: 20mm;
    }
    body {
        padding-top: 0;
    }
}
</style>
'''
        html_content = html_content.replace('</head>', f'{footer_style}</head>', 1)
        
        # Write modified HTML
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return True
    except Exception as e:
        print(f"Warning: Could not inject header: {e}")
        return False

def generate_html_from_markdown():
    """Generate HTML from markdown using Pandoc"""
    print("Converting markdown to HTML...")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "ARCHITECTURE.md")
    css_file = os.path.join(script_dir, "style.css")
    logo_file = os.path.join(script_dir, "logo.png")
    temp_html = os.path.join(script_dir, "ARCHITECTURE_temp.html")
    
    cmd = [
        "pandoc",
        input_file,
        "--from", "markdown",
        "--to", "html5",
        "--standalone",
        f"--css={css_file}",
        "--metadata", "title=System Architecture Documentation",
        "--embed-resources",
        "--output", temp_html
    ]
    
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print("Error: Failed to convert markdown to HTML")
        sys.exit(1)
    
    # Inject header with logo
    if os.path.exists(logo_file):
        print("Embedding header with logo...")
        inject_header_into_html(temp_html, logo_file)
    
    return temp_html

def generate_pdf_with_chrome(html_file, output_pdf, chrome_path):
    """Generate PDF using Chrome/Chromium headless mode"""
    print(f"Generating PDF using Chrome...")
    
    html_path = f"file:///{os.path.abspath(html_file).replace(os.sep, '/')}"
    
    cmd = [
        chrome_path,
        "--headless",
        "--disable-gpu",
        "--print-to-pdf=" + os.path.abspath(output_pdf),
        "--print-to-pdf-no-header",
        html_path
    ]
    
    result = subprocess.run(cmd, capture_output=True)
    return result.returncode == 0

def generate_pdf_with_wkhtmltopdf(html_file, output_pdf):
    """Fallback to wkhtmltopdf"""
    print("Generating PDF using wkhtmltopdf...")
    
    cmd = [
        "wkhtmltopdf",
        "--enable-local-file-access",
        "--encoding", "UTF-8",
        "--print-media-type",
        "--margin-top", "20mm",
        "--margin-bottom", "20mm",
        "--margin-left", "20mm",
        "--margin-right", "20mm",
        "--header-center", "Full Developer Installation Stack - Architecture Documentation",
        "--header-font-size", "9",
        "--header-line",
        "--footer-center", "Page [page] of [toPage]",
        "--footer-font-size", "9",
        "--footer-line",
        html_file,
        output_pdf
    ]
    
    result = subprocess.run(cmd)
    return result.returncode == 0

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_pdf = os.path.join(script_dir, "ARCHITECTURE.pdf")
    
    print("=" * 60)
    print("PDF Generation with Emoji Support")
    print("=" * 60)
    print()
    
    # Step 1: Generate HTML
    try:
        html_file = generate_html_from_markdown()
    except Exception as e:
        print(f"Error generating HTML: {e}")
        sys.exit(1)
    
    # Step 2: Try Chrome first (best emoji support)
    chrome_path = check_chrome()
    success = False
    
    if chrome_path:
        print(f"Found Chrome at: {chrome_path}")
        success = generate_pdf_with_chrome(html_file, output_pdf, chrome_path)
        
        if success:
            print()
            print("✓ Success! PDF generated with full emoji support")
            print(f"  Output: {output_pdf}")
    
    # Step 3: Fallback to wkhtmltopdf (limited emoji support)
    if not success:
        if chrome_path:
            print("Chrome PDF generation failed, falling back to wkhtmltopdf...")
        else:
            print("Chrome not found, using wkhtmltopdf (limited emoji support)...")
        
        success = generate_pdf_with_wkhtmltopdf(html_file, output_pdf)
        
        if success:
            print()
            print("✓ PDF generated (note: emojis may not render correctly)")
            print(f"  Output: {output_pdf}")
            print()
            print("  To get full emoji support, install Google Chrome:")
            print("  https://www.google.com/chrome/")
    
    # Cleanup
    try:
        os.remove(html_file)
    except:
        pass
    
    if not success:
        print()
        print("✗ Error: PDF generation failed")
        sys.exit(1)
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()

