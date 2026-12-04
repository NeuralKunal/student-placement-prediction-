@echo off
cd /d "D:\STUDENT PLACEMENT"

start "FastAPI" cmd /k ".venv\Scripts\python.exe -m uvicorn api.main:app --reload"

timeout /t 3 /nobreak > nul

start "Streamlit" cmd /k ".venv\Scripts\python.exe -m streamlit run app.py"

timeout /t 5 /nobreak > nul
 start "" http://localhost:8501