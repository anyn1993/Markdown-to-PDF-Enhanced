# 🚀 Quick Start - PDF Converter GUI

## What You Got

A complete GUI application for converting Markdown to PDF with these files:

```
templates/
├── pdf_converter_gui.py    # Main GUI application
├── launch_gui.bat          # Windows launcher
├── launch_gui.sh           # Linux/Mac launcher
├── build_exe.bat           # Build Windows .exe
├── build_exe.sh            # Build Linux/Mac executable
├── requirements-gui.txt    # Python dependencies
└── GUI_README.md          # Full documentation
```

## 3 Ways to Use It

### 1️⃣ Run Directly (Easiest)

**Windows:**
```batch
cd templates
launch_gui.bat
```

**Linux/Mac:**
```bash
cd templates
chmod +x launch_gui.sh
./launch_gui.sh
```

### 2️⃣ Build Standalone .exe (Recommended for Distribution)

**Windows:**
```batch
cd templates
build_exe.bat
```

Then distribute: `dist\PDF-Converter.exe`

**Linux/Mac:**
```bash
cd templates
chmod +x build_exe.sh
./build_exe.sh
```

Then distribute: `dist/PDF-Converter`

### 3️⃣ Run with Python Directly

```bash
cd templates
python pdf_converter_gui.py
```

## Using the Application

1. **Click "Browse"** next to "Input Markdown File"
2. **Select your .md file**
3. **Click "Browse"** next to "Output PDF File" (or it auto-fills)
4. **(Optional)** Set custom CSS or logo
5. **Click "🚀 Generate PDF"**
6. **Done!** Your PDF is ready

## Features

✅ **User-friendly interface** - No command line needed  
✅ **File browser** - Easy file selection  
✅ **Progress bar** - Visual feedback  
✅ **Auto-detect Chrome** - Best emoji support  
✅ **Custom styling** - Use your own CSS  
✅ **Logo support** - Embed logo in header  
✅ **Status messages** - Know what's happening  
✅ **Error handling** - Clear error messages  

## Building the .exe

### Prerequisites
```bash
pip install pyinstaller
```

### Build Command
```batch
cd templates
build_exe.bat    # Windows
# or
./build_exe.sh   # Linux/Mac
```

### Result
- **Output:** `dist/PDF-Converter.exe` (or `PDF-Converter` on Linux/Mac)
- **Size:** ~15-20 MB (includes Python + dependencies)
- **Standalone:** No Python installation needed on target machine
- **Portable:** Single file, no installation required

## Distribution

To share with others:

1. **Build the .exe** using `build_exe.bat`
2. **Copy** `dist/PDF-Converter.exe`
3. **Send to users** - They can double-click to run!

### ⚠️ Important Notes:
- Users still need **Pandoc** installed
- Users need **Chrome** for emoji support (or wkhtmltopdf as fallback)
- The .exe is self-contained for everything else

## Troubleshooting

### GUI doesn't open
- Make sure Python 3.7+ is installed
- Check if tkinter is installed: `python -m tkinter`

### "Pandoc not found"
- Install Pandoc: https://pandoc.org/installing.html

### Emojis render as squares
- Install Google Chrome: https://www.google.com/chrome/

### Build fails
- Install PyInstaller: `pip install pyinstaller`
- Run in templates directory
- Check error messages

## Next Steps

Want to customize?
1. **Change colors** - Edit the GUI code colors in `pdf_converter_gui.py`
2. **Add features** - Modify the Python script
3. **Change icon** - Replace `logo.png` and rebuild
4. **Rebrand** - Update title and text in the code

See `GUI_README.md` for full documentation!

---

**Enjoy your new PDF converter! 📄✨**

