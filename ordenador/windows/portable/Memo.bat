@echo off
setlocal
cd /d "%~dp0"
set "CP=app\memo.jar;app\slf4j.jar;app\android-json.jar;app\pdfbox.jar;app\fontbox.jar;app\pdfbox-io.jar;app\cl.jar;app\concentus.jar;app\vorbis.jar;app\jlayer.jar;app\javacpp.jar;app\leptonica.jar;app\tesseract.jar;app\javacpp-windows-x86_64.jar;app\leptonica-windows-x86_64.jar;app\tesseract-windows-x86_64.jar;app\sqlite.jar"
set "OPTS=-Dmemo.programa=. -Duser.language=es -Xmx1400m -XX:+UseSerialGC -Dsun.java2d.d3d=false -Dsun.awt.noerasebackground=true -Djava.net.useSystemProxies=true"
where javaw >nul 2>nul
if %errorlevel%==0 (
  start "" javaw %OPTS% -cp "%CP%" escritorio.Ventana
) else (
  where java >nul 2>nul
  if %errorlevel%==0 (
    java %OPTS% -cp "%CP%" escritorio.Ventana
  ) else (
    echo No se encuentra Java. Comprueba que el JDK esta instalado y en el PATH.
    echo Prueba a escribir  java -version  en esta ventana.
    pause
  )
)
