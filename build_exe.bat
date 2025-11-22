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

REM Check for pandoc installation
echo Checking for Pandoc installation...
where pandoc >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo   [OK] Pandoc found - will be bundled with executable
) else (
    echo   [WARNING] Pandoc not found. The .exe will require pandoc to be installed separately.
    echo   Download from: https://pandoc.org/installing.html
)
echo.

echo Building executable...
echo.

REM Build the executable using the spec file
pyinstaller --noconfirm PDF-Converter.spec

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo SUCCESS!
    echo ========================================
    echo.
    echo Executable created: dist\PDF-Converter.exe
    echo.
    echo The .exe is standalone and portable. It includes:
    echo   - GUI application
    echo   - CSS styling
    echo   - Logo image
    echo   - Pandoc (if it was found on your system)
    echo.
    echo You can now run the application by double-clicking:
    echo   dist\PDF-Converter.exe
    echo.
    echo NOTE: For PDF generation, the .exe can use:
    echo   1. Bundled Pandoc (if available)
    echo   2. Google Chrome (for best emoji support)
    echo   3. wkhtmltopdf (fallback)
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

