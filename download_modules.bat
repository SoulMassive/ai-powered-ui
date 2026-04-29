@echo off
echo ==========================================
echo   AI Based UI - Dependency Installer
echo ==========================================

echo.
echo [1/2] Installing Python Dependencies...
pip install -r requirements.txt

echo.
echo [2/2] Installing Node.js Modules...
npm install

echo.
echo ==========================================
echo   Installation Complete!
echo   To start the project, run: npm start
echo ==========================================
pause
