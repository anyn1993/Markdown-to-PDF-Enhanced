# PDF Generation Tools

This folder contains multiple tools for converting Markdown to PDF. Choose the one that fits your needs!

## 📁 What's Inside

### GUI Application (Recommended) 🎨
Modern graphical interface - no command line needed!

**Files:**
- `pdf_converter_gui.py` - Main GUI application
- `launch_gui.bat` / `launch_gui.sh` - Quick launchers
- `build_exe.bat` / `build_exe.sh` - Build standalone executable

**Use it:**
```batch
launch_gui.bat              # Windows
./launch_gui.sh             # Linux/Mac
```

**Build .exe:**
```batch
build_exe.bat               # Creates dist/PDF-Converter.exe
```

### Command-Line Scripts 💻
Simple scripts for automated/batch processing

**Files:**
- `generate_pdf.py` - Python script with Chrome/emoji support
- `generate-pdf.bat` / `generate-pdf.sh` - Shell wrappers

**Use it:**
```batch
cd templates
generate-pdf.bat           # Windows
./generate-pdf.sh          # Linux/Mac
python generate_pdf.py     # Cross-platform
```

### Styling & Assets 🎨
- `style.css` - Professional PDF styling
- `logo.png` - Logo for PDF headers
- `header-simple.html` - Header template (reference)
- `footer-simple.html` - Footer template (reference)

## 🎯 Which Tool Should I Use?

### Use GUI App if you want:
- ✅ User-friendly interface
- ✅ File browser for easy selection
- ✅ Visual feedback and progress
- ✅ Convert different files each time
- ✅ Share with non-technical users

### Use Command-Line if you want:
- ✅ Automation and scripting
- ✅ Batch processing
- ✅ Same file converted repeatedly
- ✅ Integration with other tools
- ✅ Faster for power users

## 🚀 Quick Start

### Method 1: GUI (Easiest)
```batch
# Windows
launch_gui.bat

# Linux/Mac
chmod +x launch_gui.sh
./launch_gui.sh
```

### Method 2: Command Line
```batch
# Edit the script to set your input file
# Then run:
generate-pdf.bat           # Windows
./generate-pdf.sh          # Linux/Mac
```

### Method 3: Build Standalone .exe
```batch
# Install PyInstaller
pip install pyinstaller

# Build executable
build_exe.bat              # Windows
./build_exe.sh             # Linux/Mac

# Run the .exe
dist\PDF-Converter.exe
```

## 📚 Documentation

- **GUI_README.md** - Full GUI documentation
- **QUICK_START_GUI.md** - Quick start guide for GUI
- **README_TOOLS.md** - This file

## ⚙️ Requirements

### All Tools Need:
- Python 3.7+
- Pandoc

### For Best Results:
- Google Chrome (emoji support)
- OR wkhtmltopdf (fallback)

### For Building .exe:
- PyInstaller: `pip install pyinstaller`

## 📝 Examples

### GUI: Convert Any File
1. Launch GUI: `launch_gui.bat`
2. Browse for file
3. Click Generate
4. Done! ✅

### Command Line: Automate
```bash
# Edit generate_pdf.py to set your file
python generate_pdf.py

# Or modify script for your needs
python generate_pdf.py --input myfile.md --output myfile.pdf
```

### Distribute to Users
```batch
# Build once
build_exe.bat

# Share this file with anyone:
dist\PDF-Converter.exe

# They don't need Python!
```

## 🎨 Customization

### Change PDF Styling
Edit `style.css` - controls fonts, colors, spacing

### Change Logo
Replace `logo.png` - appears in PDF header

### Change GUI Colors
Edit `pdf_converter_gui.py` - search for color codes like `#3498db`

## 💡 Tips

1. **First time?** Use the GUI - it's easiest!
2. **Frequent use?** Build the .exe for faster access
3. **Automation?** Use the command-line scripts
4. **Sharing?** Build .exe and distribute

## 🐛 Troubleshooting

**Problem:** GUI won't start  
**Solution:** Check Python is installed: `python --version`

**Problem:** Pandoc not found  
**Solution:** Install from https://pandoc.org/installing.html

**Problem:** Emojis show as squares  
**Solution:** Install Chrome: https://www.google.com/chrome/

**Problem:** Can't build .exe  
**Solution:** Install PyInstaller: `pip install pyinstaller`

## 📦 Files Overview

```
templates/
│
├── 🎨 GUI Application
│   ├── pdf_converter_gui.py      # Main GUI app
│   ├── launch_gui.bat/sh          # Quick launchers
│   ├── build_exe.bat/sh           # Build executable
│   ├── GUI_README.md              # GUI documentation
│   └── QUICK_START_GUI.md         # Quick start
│
├── 💻 Command-Line Tools
│   ├── generate_pdf.py            # Python script
│   ├── generate-pdf.bat           # Windows script
│   └── generate-pdf.sh            # Linux/Mac script
│
├── 🎨 Assets & Styling
│   ├── style.css                  # PDF styling
│   ├── logo.png                   # Header logo
│   ├── header-simple.html         # Header template
│   └── footer-simple.html         # Footer template
│
└── 📚 Documentation
    ├── README_TOOLS.md            # This file
    ├── GUI_README.md              # GUI guide
    ├── QUICK_START_GUI.md         # Quick start
    └── requirements-gui.txt       # Python deps
```

## 🎯 What's Next?

1. **Try the GUI:** Run `launch_gui.bat`
2. **Test with a file:** Convert ARCHITECTURE.md to PDF
3. **Build .exe:** Run `build_exe.bat` for portable version
4. **Share it:** Give the .exe to colleagues

---

**Happy PDF converting! 📄✨**

Need help? Check the documentation files or run the tools to see them in action!

