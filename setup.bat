@echo off
echo 🚀 Setting up Watsonx.ai Chatbot with RAG
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found: 
python --version

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip.
    pause
    exit /b 1
)

echo ✅ pip found:
pip --version

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo 📚 Installing dependencies...
pip install -r requirements.txt

echo.
echo 🎉 Setup complete!
echo.
echo Next steps:
echo 1. Set your Watsonx.ai credentials:
echo    set IBM_CLOUD_API_KEY=your_api_key
echo    set ML_SERVICE_URL=your_service_url
echo    set WATSONX_PROJECT_ID=your_project_id
echo.
echo 2. Test your setup:
echo    python test_watson.py
echo.
echo 3. Run the application:
echo    streamlit run app.py
echo.
echo 4. Open your browser to: http://localhost:8501
echo.
echo 📖 For more information, see README.md
pause 