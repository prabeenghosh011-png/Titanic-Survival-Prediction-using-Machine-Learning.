@echo off
cd /d "%~dp0backend"
set PY="%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
if not exist %PY% set PY=python
if not exist model.pkl %PY% train_model.py
start "" /min cmd /c "timeout /t 4 >nul & start http://127.0.0.1:5001"
%PY% app.py
pause
