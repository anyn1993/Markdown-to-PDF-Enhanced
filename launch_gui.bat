@echo off
REM Quick launcher for PDF Converter GUI

echo Starting PDF Converter...
python pdf_converter_gui.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Error: Failed to start application
    echo Make sure Python is installed
    pause
)

