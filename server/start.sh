#!/bin/bash
echo "[+] Installing dependencies..."
pip3 install -r requirements.txt --quiet
echo "[+] Starting server..."
python3 app.py
