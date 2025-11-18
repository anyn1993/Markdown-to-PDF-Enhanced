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

echo "Building executable..."
echo

# Build the executable
pyinstaller --noconfirm \
    --onefile \
    --windowed \
    --name "PDF-Converter" \
    --add-data "style.css:." \
    --add-data "logo.png:." \
    pdf_converter_gui.py

if [ $? -eq 0 ]; then
    echo
    echo "========================================"
    echo "SUCCESS!"
    echo "========================================"
    echo
    echo "Executable created: dist/PDF-Converter"
    echo
    echo "You can now run the application:"
    echo "  ./dist/PDF-Converter"
    echo
    echo "The executable includes the CSS and logo files embedded."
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

