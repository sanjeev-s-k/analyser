#!/usr/bin/env python3
"""
Launcher for CRPF / Enterprise IT System Log Analyzer
Centralized Cross-Location Threat Correlation & Explainable Risk Assessment
"""

import sys
import os
import webbrowser

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.server import run_server

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"[*] Starting Central IT System Log Analyzer on http://127.0.0.1:{port}")
    run_server(host="127.0.0.1", port=port)
