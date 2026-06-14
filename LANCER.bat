@echo off
chcp 65001 >nul 2>&1
title Chalet Mobile - PFE M2
color 0A
cls
echo.
echo  ================================================
echo    CHALET MOBILE ^| PFE M2
echo  ================================================
echo.
echo  Demarrage en cours...
echo.

cd /d "%~dp0backend"

echo  [1/2] Installation des dependances Python...
pip install flask flask-sqlalchemy flask-jwt-extended flask-cors pymysql python-dotenv werkzeug anthropic -q
echo       OK
echo.

echo  [2/2] Lancement du serveur Flask...
echo.
echo  ------------------------------------------------
echo    Acces : http://127.0.0.1:5000
echo    Admin : admin@chaletmobile.dz / Admin123!
echo    Agent : agent@chaletmobile.dz / Agent123!
echo  ------------------------------------------------
echo.

start "" "http://127.0.0.1:5000"
python app.py
pause
