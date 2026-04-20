@echo off
echo ========================================
echo Paperclip CrewAI - Streamlit UI
echo ========================================
echo.

echo Installing dependencies...
pip install streamlit requests pandas

echo.
echo Starting Streamlit UI...
echo.
echo Make sure the backend is running at http://localhost:3100
echo.

streamlit run app.py
