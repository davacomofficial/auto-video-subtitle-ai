@echo off
cd /d %~dp0

title Auto Subtitle AI

echo =====================================
echo      AUTO SUBTITLE AI STARTER
echo =====================================
echo.

:: =========================
:: CHECK VENV
:: =========================
if not exist venv (
    echo [INFO] Virtual environment not found...
    echo [INFO] Creating virtual environment...
    
    python -m venv venv

    echo.
)

:: =========================
:: ACTIVATE VENV
:: =========================
call venv\Scripts\activate

:: =========================
:: INSTALL REQUIREMENTS
:: =========================
echo [INFO] Installing requirements...
pip install -r requirements.txt

echo.
echo =====================================
echo Starting Flask App...
echo =====================================
echo.

:: =========================
:: RUN APP
:: =========================
python app.py

pause