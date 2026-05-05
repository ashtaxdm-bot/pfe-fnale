@echo off
title Chalet Mobile — Backend Flask
cd /d "%~dp0backend"
echo.
echo ============================================================
echo   CHALET MOBILE — PFE M2 DATA SCIENCE
echo ============================================================
echo.
echo [1/3] Installation des dependances...
pip install flask flask-sqlalchemy flask-jwt-extended flask-cors pymysql python-dotenv werkzeug -q 2>nul
echo [OK] Dependances OK
echo.
echo [2/3] Demarrage Flask + migration DB automatique...
echo.
echo   Site     : http://127.0.0.1:5000
echo   Agent    : http://127.0.0.1:5000/AGENT.html
echo   Admin    : http://127.0.0.1:5000/ADMIN-dashboard.html
echo   Admin ID : admin@chaletmobile.dz / Admin123!
echo.
echo   NE PAS fermer cette fenetre !
echo ============================================================
echo.
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:5000/init-db"
timeout /t 3 /nobreak >nul
start "" "http://127.0.0.1:5000"
python app.py
pause
