#!/bin/bash
# PDF Generation Script for Linux/Mac
# This script generates a professional PDF from markdown with emoji support

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Run Python script with emoji support
python "$SCRIPT_DIR/generate_pdf.py"

exit $?
