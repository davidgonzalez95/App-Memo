@echo off
cd /d "%~dp0"
where javaw >nul 2>nul
if %errorlevel%==0 (
  start "" javaw @app/opciones.txt
) else (
  echo No se encuentra Java. Comprueba que el JDK esta instalado y en el PATH.
  echo Prueba a escribir  java -version  en esta ventana.
  pause
)
