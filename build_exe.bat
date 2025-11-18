@echo off
REM Build script to create standalone .exe for PDF Converter

echo ========================================
echo Building PDF Converter GUI to .exe
echo ========================================
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
    echo.
)

echo Building executable...
echo.

REM Build the executable
pyinstaller --noconfirm ^
    --onefile ^
    --windowed ^
    --name "PDF-Converter" ^
    --icon=logo.png ^
    --add-data "style.css;." ^
    --add-data "logo.png;." ^
    pdf_converter_gui.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo SUCCESS!
    echo ========================================
    echo.
    echo Executable created: dist\PDF-Converter.exe
    echo.
    echo You can now run the application by double-clicking:
    echo   dist\PDF-Converter.exe
    echo.
    echo The .exe includes the CSS and logo files embedded.
    echo.
) else (
    echo.
    echo ========================================
    echo ERROR!
    echo ========================================
    echo.
    echo Failed to build executable.
    echo Please check the error messages above.
    echo.
    exit /b 1
)

pause

