@echo off
REM PDF Generation Script for Windows
REM This script generates a professional PDF from markdown with emoji support

setlocal

REM Get script directory
set SCRIPT_DIR=%~dp0

REM Run Python script with emoji support
python "%SCRIPT_DIR%generate_pdf.py"

exit /b %ERRORLEVEL%

endlocal
