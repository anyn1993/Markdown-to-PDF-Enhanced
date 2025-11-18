# Markdown to PDF Converter

A powerful, user-friendly tool for converting Markdown files to professional PDFs with full emoji support, custom styling, and logo embedding. Available as both a modern GUI application and command-line tool.

![License](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

> 🤔 **Not sure which tool to use?** Check out [README_TOOLS.md](README_TOOLS.md) for a comparison of GUI vs CLI tools!

## ✨ Features

- **🎨 Modern GUI** - Beautiful, intuitive interface with visual feedback
- **💻 Command-Line Tools** - Perfect for automation and batch processing
- **😀 Full Emoji Support** - Renders emojis correctly using Chrome/Chromium
- **🎨 Custom Styling** - Apply your own CSS for professional formatting
- **🖼️ Logo Embedding** - Add branded headers to your PDFs
- **📦 Standalone Executable** - Build to `.exe` for easy distribution
- **🌐 Cross-Platform** - Works on Windows, Linux, and macOS
- **⚡ Fast & Reliable** - Powered by Pandoc for high-quality conversions

## 📋 Table of Contents

- [Screenshots](#screenshots)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Usage](#usage)
  - [GUI Application](#gui-application)
  - [Command-Line Tool](#command-line-tool)
- [Building Executables](#building-executables)
- [Customization](#customization)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Requirements](#requirements)
- [Additional Documentation](#additional-documentation)
- [License](#license)

## 🖼️ Screenshots

### GUI Application
The application features a clean, modern interface with:
- Easy file selection via browse buttons
- Real-time status updates
- Progress indicators
- Optional CSS and logo customization

## 🚀 Quick Start

> 💡 **New to the project?** Check out the [Quick Start GUI Guide](QUICK_START_GUI.md) for a streamlined introduction!

### Option 1: GUI Application (Recommended for most users)

**Windows:**
```batch
# Launch the GUI
launch_gui.bat
```

**Linux/macOS:**
```bash
chmod +x launch_gui.sh
./launch_gui.sh
```

### Option 2: Command-Line Tool

```bash
# Run the Python script directly
python generate_pdf.py
```

### Option 3: Use Pre-built Executable

If you have a pre-built executable:
```batch
# Windows
dist\PDF-Converter.exe

# Linux/macOS
./dist/PDF-Converter
```

## 📥 Installation

### Prerequisites

1. **Python 3.7 or higher**
   - Download from [python.org](https://www.python.org/downloads/)

2. **Pandoc** (Required for Markdown conversion)
   - **Windows**: Download installer from [pandoc.org](https://pandoc.org/installing.html)
   - **Linux**: `sudo apt-get install pandoc` or `sudo yum install pandoc`
   - **macOS**: `brew install pandoc`

3. **Google Chrome** (Recommended for best emoji support)
   - Download from [google.com/chrome](https://www.google.com/chrome/)
   - **Alternative**: Install `wkhtmltopdf` (limited emoji support)

### Installing Python Dependencies

For building executables (optional):
```bash
pip install -r requirements-gui.txt
```

This installs:
- `pyinstaller` - For building standalone executables

**Note**: The application uses only Python standard library modules (`tkinter`, `subprocess`, `base64`, etc.) for core functionality.

### Verifying Installation

```bash
# Check Python version
python --version

# Check Pandoc installation
pandoc --version

# Check Chrome installation (Windows)
where chrome.exe

# Check Chrome installation (Linux/macOS)
which google-chrome
```

## 📖 Usage

### GUI Application

> 📖 **For detailed GUI documentation**, see the [Complete GUI Guide](GUI_README.md)

#### Launching the GUI

**Method 1: Using Launch Scripts**
```batch
# Windows
launch_gui.bat

# Linux/macOS
chmod +x launch_gui.sh
./launch_gui.sh
```

**Method 2: Direct Python Execution**
```bash
python pdf_converter_gui.py
```

#### Using the Application

1. **Select Input File**
   - Click "Browse" next to "Input Markdown File"
   - Choose your `.md` file

2. **Select Output Location** (optional)
   - Click "Browse" next to "Output PDF File"
   - Choose destination (auto-fills if not specified)

3. **Configure Optional Settings**
   - **CSS Style**: Custom CSS file for styling (default: `style.css`)
   - **Logo Image**: Logo for PDF header (default: `logo.png`)

4. **Generate PDF**
   - Click "🚀 Generate PDF"
   - Wait for processing (progress bar shows activity)
   - Success message appears when complete

### Command-Line Tool

The command-line tool (`generate_pdf.py`) is designed for automation and batch processing.

> 💡 **Want to compare tools?** See [README_TOOLS.md](README_TOOLS.md) for a detailed comparison of GUI vs CLI options.

#### Basic Usage

```bash
python generate_pdf.py
```

**Note**: By default, the script is configured to convert a file named `ARCHITECTURE.md` in the same directory. Edit the script to change the input file:

```python
# In generate_pdf.py, modify these lines:
input_file = os.path.join(script_dir, "YOUR_FILE.md")
output_pdf = os.path.join(script_dir, "YOUR_OUTPUT.pdf")
```

#### Using Shell Wrappers

**Windows:**
```batch
generate-pdf.bat
```

**Linux/macOS:**
```bash
chmod +x generate-pdf.sh
./generate-pdf.sh
```

#### Features

- Automatic Chrome detection for emoji support
- Falls back to wkhtmltopdf if Chrome unavailable
- Embedded logo in PDF header
- Custom CSS styling
- Base64-encoded assets for portability

## 🔨 Building Executables

Create a standalone executable that doesn't require Python installation.

> 📖 **For detailed build instructions and advanced options**, see the [GUI README](GUI_README.md#building-the-executable)

### Windows

```batch
build_exe.bat
```

**Output**: `dist\PDF-Converter.exe` (~15-20 MB)

### Linux/macOS

```bash
chmod +x build_exe.sh
./build_exe.sh
```

**Output**: `dist/PDF-Converter`

### What Gets Included

The executable includes:
- ✅ All Python code and dependencies
- ✅ Embedded CSS file (`style.css`)
- ✅ Embedded logo image (`logo.png`)
- ✅ tkinter GUI framework

### What Users Still Need

- **Pandoc** - Must be installed separately
- **Chrome or wkhtmltopdf** - For PDF generation

### Distribution

To share your application:

1. Build the executable using the build script
2. Test on a clean machine without Python
3. Distribute the executable file from the `dist/` folder
4. Provide installation instructions for Pandoc and Chrome

**Optional**: Create an installer bundle that includes Pandoc and Chrome using tools like:
- **Windows**: Inno Setup, NSIS
- **macOS**: create-dmg, Packages
- **Linux**: dpkg, AppImage

## 🎨 Customization

### Modifying PDF Styling

Edit `style.css` to customize PDF appearance:

```css
/* Example: Change heading colors */
h1 {
    color: #2c3e50;
    border-bottom: 3px solid #3498db;
}

/* Example: Adjust page margins */
@page {
    margin: 20mm;
}

/* Example: Custom code block styling */
pre {
    background-color: #f8f9fa;
    border-left: 4px solid #3498db;
    padding: 15px;
}
```

### Changing the Logo

Replace `logo.png` with your own logo:
- Recommended size: 200-400px width, 50-100px height
- Supported formats: PNG, JPG, GIF
- Transparent background recommended

### Customizing GUI Colors

Edit `pdf_converter_gui.py` to change the interface colors:

```python
# Title bar background
title_frame = tk.Frame(self.root, bg="#3498db")  # Change this color

# Button colors
bg="#27ae60"  # Success button color
bg="#3498db"  # Browse button color
```

### Customizing Headers/Footers

The header is injected directly into the HTML. To customize, modify the `inject_header` function in either:
- `pdf_converter_gui.py` (for GUI)
- `generate_pdf.py` (for CLI)

Reference templates are provided:
- `header-simple.html` - Example header template
- `footer-simple.html` - Example footer template

## 📁 Project Structure

```
Markdown-to-PDF-Enhanced/
│
├── pdf_converter_gui.py      # Main GUI application
├── generate_pdf.py            # Command-line conversion script
│
├── launch_gui.bat             # Windows launcher for GUI
├── launch_gui.sh              # Linux/Mac launcher for GUI
├── generate-pdf.bat           # Windows launcher for CLI
├── generate-pdf.sh            # Linux/Mac launcher for CLI
│
├── build_exe.bat              # Windows build script
├── build_exe.sh               # Linux/Mac build script
├── PDF-Converter.spec         # PyInstaller configuration
│
├── style.css                  # PDF styling (customize this!)
├── logo.png                   # Header logo (replace with yours!)
├── header-simple.html         # Example header template
├── footer-simple.html         # Example footer template
│
├── requirements-gui.txt       # Python dependencies
├── README.md                  # This file (main documentation)
├── LICENSE                    # GNU AGPL v3 license
│
├── 📚 Documentation Files
├── GUI_README.md              # Detailed GUI documentation → See: GUI_README.md
├── QUICK_START_GUI.md         # Quick start guide → See: QUICK_START_GUI.md
├── README_TOOLS.md            # Tools comparison guide → See: README_TOOLS.md
│
├── build/                     # Build artifacts (generated)
└── dist/                      # Distribution files (generated)
    └── PDF-Converter.exe      # Built executable
```

### Key Files Explained

| File | Purpose |
|------|---------|
| `pdf_converter_gui.py` | GUI application with tkinter interface |
| `generate_pdf.py` | Command-line tool for conversions |
| `style.css` | CSS styling applied to generated PDFs |
| `logo.png` | Logo embedded in PDF headers |
| `requirements-gui.txt` | Python packages needed for building |
| `build_exe.bat/sh` | Scripts to create standalone executables |
| `launch_gui.bat/sh` | Quick launch scripts for the GUI |
| `PDF-Converter.spec` | PyInstaller build configuration |
| [`GUI_README.md`](GUI_README.md) | Complete GUI application guide |
| [`QUICK_START_GUI.md`](QUICK_START_GUI.md) | Quick start and getting started guide |
| [`README_TOOLS.md`](README_TOOLS.md) | Comparison of GUI vs CLI tools |

## 🔧 Troubleshooting

### Common Issues

#### "Pandoc not found" Error

**Problem**: Pandoc is not installed or not in PATH

**Solution**:
1. Install Pandoc from [pandoc.org](https://pandoc.org/installing.html)
2. Verify installation: `pandoc --version`
3. Restart your terminal/command prompt

#### Emojis Render as Squares or Missing

**Problem**: Chrome not installed or not detected

**Solution**:
1. Install Google Chrome: [google.com/chrome](https://www.google.com/chrome/)
2. Verify installation: `where chrome.exe` (Windows) or `which google-chrome` (Linux/Mac)
3. Alternative: Install wkhtmltopdf (note: limited emoji support)

#### GUI Won't Start

**Problem**: tkinter not available or Python version too old

**Solution**:
1. Check Python version: `python --version` (requires 3.7+)
2. Test tkinter: `python -m tkinter`
3. Install tkinter:
   - **Ubuntu/Debian**: `sudo apt-get install python3-tk`
   - **Fedora**: `sudo dnf install python3-tkinter`
   - **macOS/Windows**: Usually included with Python

#### "ModuleNotFoundError" When Running Executable

**Problem**: PyInstaller didn't include all dependencies

**Solution**:
1. Rebuild with `--onedir` instead of `--onefile` for debugging
2. Add missing modules explicitly in the build script:
   ```batch
   --hidden-import=module_name
   ```

#### PDF Generation Fails Silently

**Problem**: Chrome or wkhtmltopdf failing to generate PDF

**Solution**:
1. Run in console mode to see errors:
   ```bash
   python pdf_converter_gui.py
   ```
2. Check Chrome can run: `chrome --version`
3. Try wkhtmltopdf as fallback: `wkhtmltopdf --version`
4. Check file permissions on output directory

#### File Paths with Spaces Cause Issues

**Problem**: Spaces in file paths not handled correctly

**Solution**: This should be handled automatically, but if issues occur:
- Avoid spaces in file names
- Use quotes around paths in command-line usage

### Getting More Help

If you encounter issues not covered here:

1. Check the detailed documentation:
   - [`GUI_README.md`](GUI_README.md) - Comprehensive GUI guide
   - [`QUICK_START_GUI.md`](QUICK_START_GUI.md) - Quick reference
   - [`README_TOOLS.md`](README_TOOLS.md) - Tool comparison

2. Verify your environment:
   ```bash
   python --version
   pandoc --version
   chrome --version  # or google-chrome --version
   ```

3. Run in debug mode:
   ```bash
   python pdf_converter_gui.py
   ```

## 📋 Requirements

### System Requirements

- **Operating System**: Windows 10+, Linux (any modern distro), macOS 10.13+
- **RAM**: 256 MB minimum, 512 MB recommended
- **Disk Space**: 50 MB for application, additional space for Pandoc/Chrome

### Software Requirements

| Software | Version | Required | Purpose |
|----------|---------|----------|---------|
| Python | 3.7+ | Yes (for source) | Runtime environment |
| Pandoc | 2.0+ | Yes | Markdown to HTML conversion |
| Chrome/Chromium | Any recent | Recommended | PDF generation with emoji support |
| wkhtmltopdf | 0.12+ | Optional | Alternative PDF generator |
| PyInstaller | 6.0+ | Optional | For building executables |

### Python Packages

**Core Application**: No additional packages required (uses standard library only)

**For Building Executables**:
```
pyinstaller>=6.0.0
```

## 📚 Additional Documentation

This README provides a comprehensive overview. For more specific information, check out these additional guides:

### 📖 Documentation Files

| Document | Description | Best For |
|----------|-------------|----------|
| **[GUI_README.md](GUI_README.md)** | Complete GUI application documentation with detailed explanations of all features, build options, and advanced customization | Users who want in-depth understanding of the GUI |
| **[QUICK_START_GUI.md](QUICK_START_GUI.md)** | Quick start guide to get up and running fast with minimal reading | New users who want to start immediately |
| **[README_TOOLS.md](README_TOOLS.md)** | Comparison of GUI vs CLI tools, which to use when, and examples | Users deciding between GUI and command-line tools |

### 🎯 Which Guide Should I Read?

- **Just starting out?** → [QUICK_START_GUI.md](QUICK_START_GUI.md)
- **Want all the details?** → [GUI_README.md](GUI_README.md)
- **Choosing between tools?** → [README_TOOLS.md](README_TOOLS.md)
- **General overview?** → You're reading it! (README.md)

## 📄 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.

**What this means:**
- ✅ Free to use, modify, and distribute
- ✅ Can use for commercial purposes
- ✅ Source code must be made available
- ✅ Modifications must be shared under the same license
- ⚠️ If you run a modified version on a server, you must provide source code to users

See the [LICENSE](LICENSE) file for the full license text.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Report Bugs**: Open an issue describing the problem
2. **Suggest Features**: Share your ideas for improvements
3. **Submit Pull Requests**: Fork, modify, and submit PRs
4. **Improve Documentation**: Help make the docs clearer
5. **Share**: Star the project and tell others about it

### Development Setup

```bash
# Clone the repository
git clone <repository-url>
cd Markdown-to-PDF-Enhanced

# Test the GUI
python pdf_converter_gui.py

# Test the CLI
python generate_pdf.py

# Build executable
./build_exe.sh  # or build_exe.bat on Windows
```

## 🙏 Acknowledgments

This project uses the following open-source tools:

- **[Pandoc](https://pandoc.org/)** - Universal document converter
- **[PyInstaller](https://pyinstaller.org/)** - Python to executable packager
- **[Chrome/Chromium](https://www.chromium.org/)** - PDF rendering engine
- **Python tkinter** - GUI framework

## 📧 Support

For questions, issues, or suggestions:

- **Issues**: Use the GitHub Issues tab
- **Discussions**: Start a discussion for questions
- **Documentation**: Check out our [Additional Documentation](#additional-documentation):
  - [GUI_README.md](GUI_README.md) - Complete GUI guide
  - [QUICK_START_GUI.md](QUICK_START_GUI.md) - Quick start
  - [README_TOOLS.md](README_TOOLS.md) - Tool comparison

## 🗺️ Roadmap

Future enhancements being considered:

- [ ] Drag-and-drop file support in GUI
- [ ] Batch conversion of multiple files
- [ ] PDF preview before saving
- [ ] More built-in CSS themes
- [ ] Table of contents generation
- [ ] Custom header/footer templates via GUI
- [ ] Command-line arguments for generate_pdf.py
- [ ] Configuration file support
- [ ] Dark mode for GUI

## ⭐ Show Your Support

If you find this project useful, please consider:
- ⭐ Starring the repository
- 🐛 Reporting bugs
- 💡 Suggesting features
- 📖 Improving documentation
- 🔀 Contributing code

---

**Made with ❤️ for the open-source community**

*Last updated: November 2025*
