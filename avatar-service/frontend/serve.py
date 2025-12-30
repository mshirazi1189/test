#!/usr/bin/env python3
"""
Simple HTTP server for the frontend
Usage: python3 serve.py
"""
import http.server
import socketserver
import os

PORT = 8080
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.server.SimpleHTTPRequestHandler

print(f"Starting frontend server on http://localhost:{PORT}")
print(f"Make sure the backend is running on http://localhost:8000")
print(f"Press Ctrl+C to stop the server")
print()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
