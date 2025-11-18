# PDF Converter GUI Application

A user-friendly graphical interface for converting Markdown files to professional PDFs with emoji support.

## Features

- 📄 **Easy file selection** - Browse and select markdown files
- 🎨 **Custom styling** - Optional CSS styling support
- 🖼️ **Logo embedding** - Add your logo to PDF headers
- 😀 **Emoji support** - Full emoji rendering (via Chrome)
- 💻 **Cross-platform** - Works on Windows, Mac, and Linux
- 🚀 **Standalone .exe** - Can be compiled to executable

## Quick Start

### Running the GUI Application

**Option 1: Run directly with Python**
```bash
python pdf_converter_gui.py
```

**Option 2: Build standalone .exe (Windows)**
```batch
build_exe.bat
```
Then run: `dist\PDF-Converter.exe`

**Option 3: Build standalone executable (Linux/Mac)**
```bash
chmod +x build_exe.sh
./build_exe.sh
```
Then run: `./dist/PDF-Converter`

## Requirements

### Core Requirements
- Python 3.7+
- Pandoc (for markdown conversion)
- Google Chrome (recommended for emoji support) OR wkhtmltopdf

### Python Packages
- tkinter (usually included with Python)
- PyInstaller (only needed for building .exe)

To install PyInstaller:
```bash
pip install pyinstaller
```

## How to Use the Application

1. **Launch the application**
   - Run `python pdf_converter_gui.py`
   - Or double-click `PDF-Converter.exe` if you built it

2. **Select Input File**
   - Click "Browse" next to "Input Markdown File"
   - Choose your `.md` file

3. **Select Output Location** (optional)
   - Click "Browse" next to "Output PDF File"
   - Choose where to save the PDF
   - If not specified, saves next to input file

4. **Optional Settings**
   - **CSS Style**: Custom styling (defaults to `style.css`)
   - **Logo Image**: Logo for header (defaults to `logo.png`)

5. **Generate PDF**
   - Click "🚀 Generate PDF"
   - Wait for processing
   - Success message will appear when done

## Building the Executable

### Windows

```batch
cd templates
build_exe.bat
```

The executable will be created at: `dist\PDF-Converter.exe`

### Linux/Mac

```bash
cd templates
chmod +x build_exe.sh
./build_exe.sh
```

The executable will be created at: `dist/PDF-Converter`

## Build Options

The build script creates a **single-file executable** that includes:
- ✅ All Python code
- ✅ Embedded CSS file
- ✅ Embedded logo image
- ✅ All dependencies

You can distribute just the `.exe` file to users who don't have Python installed!

## Advanced Build Options

If you want to customize the build, edit the `build_exe.bat` or `build_exe.sh` file:

```bash
pyinstaller --noconfirm \
    --onefile \              # Single file (or --onedir for folder)
    --windowed \             # No console window (or --console to show)
    --name "PDF-Converter" \ # Output name
    --icon=logo.png \        # Application icon
    --add-data "style.css:." \  # Include CSS file
    --add-data "logo.png:." \   # Include logo file
    pdf_converter_gui.py
```

### Build Flags Explained:
- `--onefile`: Creates single executable (vs `--onedir` for folder with dependencies)
- `--windowed`: No console window (GUI only)
- `--console`: Show console window (useful for debugging)
- `--icon=logo.png`: Application icon
- `--add-data`: Include additional files (format: `source;dest` on Windows, `source:dest` on Linux/Mac)

## Troubleshooting

### "Pandoc not found" error
Install Pandoc: https://pandoc.org/installing.html

### Emojis show as squares
Install Google Chrome for best emoji support: https://www.google.com/chrome/

### Application won't start
Run in console mode to see errors:
```bash
pyinstaller --console pdf_converter_gui.py
```

### Missing files in .exe
Add them with `--add-data`:
```bash
--add-data "yourfile.ext;."
```

## Distribution

To distribute your application:

1. **Build the executable** using the build script
2. **Test it** on a clean machine (without Python)
3. **Distribute** the `dist/PDF-Converter.exe` file

The .exe is self-contained and includes everything except:
- Pandoc (users must install separately)
- Chrome/wkhtmltopdf (for PDF generation)

You can create an installer that bundles these dependencies using tools like:
- Inno Setup (Windows)
- NSIS (Windows)
- createinstaller (Mac)

## License

This tool is part of the Full Developer Installation Stack project.

## Support

For issues or questions, refer to the main project documentation.

