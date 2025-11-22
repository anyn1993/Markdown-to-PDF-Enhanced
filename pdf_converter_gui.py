#!/usr/bin/env python3
"""
Markdown to PDF Converter - GUI Application
A user-friendly interface for converting markdown files to PDF with emoji support
"""

import os
import sys
import subprocess
import base64
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

class PDFConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown to PDF Converter")
        self.root.geometry("700x550")
        self.root.resizable(False, False)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.css_file = tk.StringVar()
        self.logo_file = tk.StringVar()
        self.status_text = tk.StringVar(value="Ready")
        self.is_processing = False
        
        # Set default CSS and logo paths
        # When running as .exe, PyInstaller extracts files to sys._MEIPASS
        if getattr(sys, 'frozen', False):
            # Running as bundled executable
            script_dir = sys._MEIPASS
        else:
            # Running as script
            script_dir = os.path.dirname(os.path.abspath(__file__))
        
        default_css = os.path.join(script_dir, "style.css")
        default_logo = os.path.join(script_dir, "logo.png")
        
        if os.path.exists(default_css):
            self.css_file.set(default_css)
        if os.path.exists(default_logo):
            self.logo_file.set(default_logo)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#3498db", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="📄 Markdown to PDF Converter",
            font=("Segoe UI", 20, "bold"),
            bg="#3498db",
            fg="white"
        )
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(
            title_frame,
            text="Convert Markdown files to professional PDFs with emoji support",
            font=("Segoe UI", 10),
            bg="#3498db",
            fg="white"
        )
        subtitle_label.pack()
        
        # Main content
        main_frame = tk.Frame(self.root, padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input file selection
        tk.Label(main_frame, text="📥 Input Markdown File:", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        input_frame = tk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Entry(input_frame, textvariable=self.input_file, font=("Segoe UI", 10), state="readonly").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        tk.Button(input_frame, text="Browse...", command=self.select_input_file, width=12, bg="#3498db", fg="white", font=("Segoe UI", 10)).pack(side=tk.RIGHT)
        
        # Output file selection
        tk.Label(main_frame, text="📤 Output PDF File:", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        output_frame = tk.Frame(main_frame)
        output_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Entry(output_frame, textvariable=self.output_file, font=("Segoe UI", 10), state="readonly").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        tk.Button(output_frame, text="Browse...", command=self.select_output_file, width=12, bg="#3498db", fg="white", font=("Segoe UI", 10)).pack(side=tk.RIGHT)
        
        # Optional settings (collapsible)
        tk.Label(main_frame, text="⚙️ Optional Settings:", font=("Segoe UI", 11, "bold")).pack(anchor=tk.W, pady=(20, 5))
        
        # CSS file
        css_frame = tk.Frame(main_frame)
        css_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(css_frame, text="CSS Style:", font=("Segoe UI", 9), width=15, anchor=tk.W).pack(side=tk.LEFT)
        tk.Entry(css_frame, textvariable=self.css_file, font=("Segoe UI", 9), state="readonly").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 5))
        tk.Button(css_frame, text="Browse", command=self.select_css_file, width=8, font=("Segoe UI", 9)).pack(side=tk.RIGHT)
        
        # Logo file
        logo_frame = tk.Frame(main_frame)
        logo_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(logo_frame, text="Logo Image:", font=("Segoe UI", 9), width=15, anchor=tk.W).pack(side=tk.LEFT)
        tk.Entry(logo_frame, textvariable=self.logo_file, font=("Segoe UI", 9), state="readonly").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 5))
        tk.Button(logo_frame, text="Browse", command=self.select_logo_file, width=8, font=("Segoe UI", 9)).pack(side=tk.RIGHT)
        
        # Generate button
        self.generate_btn = tk.Button(
            main_frame,
            text="🚀 Generate PDF",
            command=self.generate_pdf,
            font=("Segoe UI", 12, "bold"),
            bg="#27ae60",
            fg="white",
            height=2,
            cursor="hand2"
        )
        self.generate_btn.pack(fill=tk.X, pady=(20, 10))
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(0, 10))
        
        # Status
        status_frame = tk.Frame(main_frame, bg="#ecf0f1", relief=tk.SUNKEN, bd=1)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(status_frame, text="Status:", font=("Segoe UI", 9, "bold"), bg="#ecf0f1").pack(side=tk.LEFT, padx=10, pady=5)
        tk.Label(status_frame, textvariable=self.status_text, font=("Segoe UI", 9), bg="#ecf0f1", anchor=tk.W).pack(side=tk.LEFT, fill=tk.X, expand=True, pady=5)
    
    def select_input_file(self):
        """Select input markdown file"""
        filename = filedialog.askopenfilename(
            title="Select Markdown File",
            filetypes=[("Markdown files", "*.md"), ("All files", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            # Auto-set output file (always update, not just first time)
            output_path = Path(filename).with_suffix('.pdf')
            self.output_file.set(str(output_path))
            self.status_text.set(f"Selected: {Path(filename).name}")
    
    def select_output_file(self):
        """Select output PDF file"""
        filename = filedialog.asksaveasfilename(
            title="Save PDF As",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
    
    def select_css_file(self):
        """Select CSS file"""
        filename = filedialog.askopenfilename(
            title="Select CSS File",
            filetypes=[("CSS files", "*.css"), ("All files", "*.*")]
        )
        if filename:
            self.css_file.set(filename)
    
    def select_logo_file(self):
        """Select logo file"""
        filename = filedialog.askopenfilename(
            title="Select Logo Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif"), ("All files", "*.*")]
        )
        if filename:
            self.logo_file.set(filename)
    
    def generate_pdf(self):
        """Generate PDF from markdown"""
        if self.is_processing:
            return
        
        # Validate inputs
        if not self.input_file.get():
            messagebox.showerror("Error", "Please select an input markdown file!")
            return
        
        if not self.output_file.get():
            messagebox.showerror("Error", "Please select an output PDF file location!")
            return
        
        if not os.path.exists(self.input_file.get()):
            messagebox.showerror("Error", "Input file does not exist!")
            return
        
        # Start processing in thread
        self.is_processing = True
        self.generate_btn.config(state=tk.DISABLED, bg="#95a5a6")
        self.progress.start()
        self.status_text.set("Processing...")
        
        thread = threading.Thread(target=self.process_pdf, daemon=True)
        thread.start()
    
    def process_pdf(self):
        """Process PDF generation (runs in thread)"""
        try:
            # Step 1: Generate HTML
            self.root.after(0, lambda: self.status_text.set("Converting markdown to HTML..."))
            html_file = self.generate_html()
            
            # Step 2: Inject header if logo exists
            if self.logo_file.get() and os.path.exists(self.logo_file.get()):
                self.root.after(0, lambda: self.status_text.set("Embedding logo..."))
                self.inject_header(html_file, self.logo_file.get())
            
            # Step 3: Generate PDF
            self.root.after(0, lambda: self.status_text.set("Generating PDF..."))
            chrome_path = self.find_chrome()
            
            if chrome_path:
                success = self.generate_with_chrome(html_file, chrome_path)
            else:
                success = self.generate_with_wkhtmltopdf(html_file)
            
            # Cleanup
            try:
                os.remove(html_file)
            except:
                pass
            
            # Show result
            if success:
                self.root.after(0, lambda: self.status_text.set("✓ PDF generated successfully!"))
                self.root.after(0, lambda: messagebox.showinfo(
                    "Success", 
                    f"PDF generated successfully!\n\nSaved to:\n{self.output_file.get()}"
                ))
            else:
                self.root.after(0, lambda: self.status_text.set("✗ Error: PDF generation failed"))
                self.root.after(0, lambda: messagebox.showerror(
                    "Error",
                    "PDF generation failed. Please check if Pandoc, Chrome, or wkhtmltopdf is installed."
                ))
        
        except Exception as e:
            self.root.after(0, lambda: self.status_text.set(f"✗ Error: {str(e)}"))
            self.root.after(0, lambda: messagebox.showerror("Error", f"An error occurred:\n{str(e)}"))
        
        finally:
            self.root.after(0, lambda: self.progress.stop())
            self.root.after(0, lambda: self.generate_btn.config(state=tk.NORMAL, bg="#27ae60"))
            self.is_processing = False
    
    def generate_html(self):
        """Generate HTML from markdown"""
        input_file = self.input_file.get()
        temp_html = str(Path(input_file).with_suffix('.temp.html'))
        
        # Find pandoc executable (bundled or system)
        pandoc_exe = self.find_pandoc()
        
        cmd = [
            pandoc_exe,
            input_file,
            "--from", "markdown",
            "--to", "html5",
            "--standalone",
            "--embed-resources",
            "--output", temp_html
        ]
        
        # Add CSS if provided
        if self.css_file.get() and os.path.exists(self.css_file.get()):
            cmd.insert(-2, f"--css={self.css_file.get()}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            raise Exception(f"Pandoc failed: {result.stderr}")
        
        return temp_html
    
    def inject_header(self, html_file, logo_path):
        """Inject header with logo into HTML"""
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        # Convert logo to base64
        with open(logo_path, 'rb') as f:
            logo_data = base64.b64encode(f.read()).decode('utf-8')
            logo_uri = f"data:image/png;base64,{logo_data}"
        
        # Create header
        input_name = Path(self.input_file.get()).stem
        header_html = f'''
<div style="position: fixed; top: 0; left: 0; right: 0; background: white; z-index: 1000; padding: 10px 20px; border-bottom: 2px solid #3498db;">
    <div style="display: flex; align-items: center; gap: 12px;">
        <img src="{logo_uri}" style="height: 35px; width: auto;" alt="Logo">
        <span style="font-weight: 600; color: #2c3e50; flex: 1;">{input_name}</span>
    </div>
</div>
<div style="height: 70px;"></div>
'''
        
        html_content = html_content.replace('<body>', f'<body>{header_html}', 1)
        
        # Add print styles
        style = '''
<style>
@media print {
    @page {
        margin-top: 80px;
        margin-bottom: 60px;
        margin-left: 20mm;
        margin-right: 20mm;
    }
}
</style>
'''
        html_content = html_content.replace('</head>', f'{style}</head>', 1)
        
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def find_pandoc(self):
        """Find pandoc executable (bundled or system)"""
        # First check if running as bundled exe with pandoc included
        if getattr(sys, 'frozen', False):
            bundled_pandoc = os.path.join(sys._MEIPASS, "pandoc.exe" if sys.platform == 'win32' else "pandoc")
            if os.path.exists(bundled_pandoc):
                return bundled_pandoc
        
        # Fall back to system pandoc
        return "pandoc"
    
    def find_chrome(self):
        """Find Chrome installation"""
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
        
        return None
    
    def generate_with_chrome(self, html_file, chrome_path):
        """Generate PDF using Chrome"""
        html_path = f"file:///{os.path.abspath(html_file).replace(os.sep, '/')}"
        
        cmd = [
            chrome_path,
            "--headless",
            "--disable-gpu",
            "--print-to-pdf=" + os.path.abspath(self.output_file.get()),
            "--print-to-pdf-no-header",
            html_path
        ]
        
        result = subprocess.run(cmd, capture_output=True)
        return result.returncode == 0
    
    def generate_with_wkhtmltopdf(self, html_file):
        """Generate PDF using wkhtmltopdf"""
        cmd = [
            "wkhtmltopdf",
            "--enable-local-file-access",
            "--encoding", "UTF-8",
            "--print-media-type",
            "--margin-top", "20mm",
            "--margin-bottom", "20mm",
            "--margin-left", "20mm",
            "--margin-right", "20mm",
            html_file,
            self.output_file.get()
        ]
        
        result = subprocess.run(cmd, capture_output=True)
        return result.returncode == 0


def main():
    root = tk.Tk()
    app = PDFConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

