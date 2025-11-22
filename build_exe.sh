#!/bin/bash
# Build script to create standalone executable for PDF Converter

echo "========================================"
echo "Building PDF Converter GUI to executable"
echo "========================================"
echo

# Check if PyInstaller is installed
python3 -c "import PyInstaller" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "PyInstaller not found. Installing..."
    pip3 install pyinstaller
    echo
fi

# Check for pandoc installation
echo "Checking for Pandoc installation..."
if command -v pandoc &> /dev/null; then
    echo "  [OK] Pandoc found - will be bundled with executable"
else
    echo "  [WARNING] Pandoc not found. The executable will require pandoc to be installed separately."
    echo "  Download from: https://pandoc.org/installing.html"
fi
echo

echo "Building executable..."
echo

# Build the executable using the spec file
pyinstaller --noconfirm PDF-Converter.spec

if [ $? -eq 0 ]; then
    echo
    echo "========================================"
    echo "SUCCESS!"
    echo "========================================"
    echo
    echo "Executable created: dist/PDF-Converter"
    echo
    echo "The executable is standalone and portable. It includes:"
    echo "  - GUI application"
    echo "  - CSS styling"
    echo "  - Logo image"
    echo "  - Pandoc (if it was found on your system)"
    echo
    echo "You can now run the application:"
    echo "  ./dist/PDF-Converter"
    echo
    echo "NOTE: For PDF generation, the executable can use:"
    echo "  1. Bundled Pandoc (if available)"
    echo "  2. Google Chrome (for best emoji support)"
    echo "  3. wkhtmltopdf (fallback)"
    echo
else
    echo
    echo "========================================"
    echo "ERROR!"
    echo "========================================"
    echo
    echo "Failed to build executable."
    echo "Please check the error messages above."
    echo
    exit 1
fi

