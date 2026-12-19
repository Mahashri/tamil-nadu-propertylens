@echo off
cd /d "%~dp0"
py -3 -m venv backend\.venv
call backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
cd frontend && npm install && npm run dev
