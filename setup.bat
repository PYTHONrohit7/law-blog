@echo off
REM The Law Blog - Setup Script for Windows

echo.
echo ==================================
echo   The Law Blog - Setup Script
echo ==================================
echo.

REM Create virtual environment
echo [1/6] Creating virtual environment...
python -m venv venv
if errorlevel 1 goto error

REM Activate virtual environment
echo [2/6] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 goto error

REM Install dependencies
echo [3/6] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 goto error

REM Run migrations
echo [4/6] Running database migrations...
python manage.py migrate
if errorlevel 1 goto error

REM Create superuser
echo [5/6] Creating superuser account...
python manage.py createsuperuser
if errorlevel 1 goto error

REM Collect static files
echo [6/6] Collecting static files...
python manage.py collectstatic --noinput
if errorlevel 1 goto error

echo.
echo ==================================
echo   Setup Complete!
echo ==================================
echo.
echo Next steps:
echo 1. Start the development server: python manage.py runserver
echo 2. Visit admin panel: http://localhost:8000/admin
echo 3. Login with superuser credentials
echo 4. Create some test articles!
echo.
echo Happy blogging!
echo.
goto end

:error
echo.
echo ERROR: Setup failed!
echo Please check the error messages above.
echo.

:end
pause
