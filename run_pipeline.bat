@echo off
echo 🚀 Starting Amazon Sales Data Pipeline...
echo ==================================================

REM Install dependencies if needed
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Run the main pipeline
echo.
echo 🔄 Running ETL and Visualization...
python main.py

echo.
echo ✅ Pipeline completed! Check the 'outputs' folder for charts.
pause
