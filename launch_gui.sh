#!/bin/bash
# Quick launcher for PDF Converter GUI

echo "Starting PDF Converter..."
python3 pdf_converter_gui.py

if [ $? -ne 0 ]; then
    echo
    echo "Error: Failed to start application"
    echo "Make sure Python 3 is installed"
    read -p "Press Enter to continue..."
fi

