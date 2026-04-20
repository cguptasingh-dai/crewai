@echo off
echo ========================================
echo Paperclip CrewAI - Quick Start
echo ========================================
echo.

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate

echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/5] Setting up environment file...
if not exist .env (
    copy .env.example .env
    echo Created .env file - Please add your API keys!
) else (
    echo .env file already exists
)

echo [5/5] Setup complete!
echo.
echo ========================================
echo Next Steps:
echo ========================================
echo 1. Edit .env and add your API keys
echo 2. Run: venv\Scripts\activate
echo 3. Run: python main.py
echo 4. Open: http://localhost:3100/docs
echo 5. Test: python test_api.py
echo ========================================
echo.
pause
