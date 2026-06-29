@echo off
title BG Remover
cd /d "%~dp0"
echo Starting BG Remover... a browser tab will open in a moment.
echo (Keep this window open while you use it. Close it to stop.)
echo.
".venv\Scripts\streamlit.exe" run app.py
echo.
echo BG Remover has stopped. You can close this window.
pause
