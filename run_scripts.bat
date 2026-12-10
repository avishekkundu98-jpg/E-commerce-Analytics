@echo off
setlocal

REM Navigate to project directory
cd /d "C:\Users\admin\PycharmProjects\PythonProject\E-commerce Data Analytics"

REM Set Python executable
set "PYTHON=C:\Users\admin\AppData\Local\Programs\Python\Python314\python.exe"

REM Create logs directory
if not exist "logs" mkdir "logs"

echo Pipeline started: %date% %time% > "logs\pipeline.log"

REM Extract
echo Running Extract...
"%PYTHON%" "%CD%\scripts\extract.py" >> "logs\pipeline.log" 2>&1
if errorlevel 1 goto failed

REM Transform
echo Running Transform...
"%PYTHON%" "%CD%\scripts\transform.py" >> "logs\pipeline.log" 2>&1
if errorlevel 1 goto failed

REM Validate
echo Running Validation...
"%PYTHON%" "%CD%\scripts\validate.py" >> "logs\pipeline.log" 2>&1
if errorlevel 1 goto failed

REM Load
echo Running MySQL Load...
"%PYTHON%" "%CD%\scripts\load.py" >> "logs\pipeline.log" 2>&1
if errorlevel 1 goto failed

echo Pipeline completed successfully: %date% %time% >> "logs\pipeline.log"
echo ETL Pipeline Completed Successfully!
exit /b 0

:failed
echo Pipeline failed: %date% %time% >> "logs\pipeline.log"
echo ETL Pipeline Failed. Check logs\pipeline.log
exit /b 1