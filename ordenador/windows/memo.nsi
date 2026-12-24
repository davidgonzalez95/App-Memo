; Instalador de Memo para Windows: solo para el usuario actual, sin pedir permisos de administrador.
Target amd64-unicode
Unicode true
!include MUI2.nsh
!include FileFunc.nsh
Name "Memo"
OutFile "${SALIDA}"
InstallDir "$LOCALAPPDATA\Programs\Memo"
RequestExecutionLevel user
SetCompressor /SOLID lzma
BrandingText "Memo ${VERSION}"
!define MUI_ICON "${ICONO}"
!define MUI_UNICON "${ICONO}"
!define MUI_FINISHPAGE_RUN "$INSTDIR\Memo.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Abrir Memo"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Spanish"
VIProductVersion "${VERSION}.0.0"
VIAddVersionKey ProductName "Memo"
VIAddVersionKey FileDescription "Instalador de Memo"
VIAddVersionKey FileVersion "${VERSION}"
VIAddVersionKey LegalCopyright "Memo"
!macro CERRADO
  comprueba:
  FindWindow $0 "SunAwtFrame" "Memo"
  StrCmp $0 0 sigue
  MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "Memo está abierto. Ciérralo para continuar." /SD IDCANCEL IDRETRY comprueba
  Abort
  sigue:
!macroend
Section
  !insertmacro CERRADO
!ifdef VOCES_APARTE
  ; Instalador para GitHub (máximo 100 MB por archivo): las voces van en la carpeta «voces», a su lado.
  IfFileExists "$EXEDIR\voces\de_DE-thorsten-medium.onnx" 0 faltan
  IfFileExists "$EXEDIR\voces\en_GB-cori-medium.onnx" estan
  faltan:
  MessageBox MB_OK|MB_ICONEXCLAMATION "Primero hay que descomprimir la descarga: clic derecho en el .zip, «Extraer todo», y abre el instalador desde la carpeta que se crea." /SD IDOK
  Abort
  estan:
!endif
  ; Se quita la versión anterior entera (los mazos y el progreso están en otra carpeta, %APPDATA%\Memo).
  RMDir /r "$INSTDIR\jre"
  RMDir /r "$INSTDIR\app"
  RMDir /r "$INSTDIR\voces"
  SetOutPath "$INSTDIR"
!ifdef VOCES_APARTE
  File /r /x *.onnx "${ORIGEN}/*.*"
  ClearErrors
  CopyFiles /SILENT "$EXEDIR\voces\*.onnx" "$INSTDIR\voces"
  IfErrors 0 +3
  MessageBox MB_OK|MB_ICONEXCLAMATION "No se han podido copiar las voces. Comprueba que hay sitio en el disco y vuelve a instalar." /SD IDOK
  Abort
!else
  File /r "${ORIGEN}/*.*"
!endif
  WriteUninstaller "$INSTDIR\Desinstalar.exe"
  CreateShortcut "$SMPROGRAMS\Memo.lnk" "$INSTDIR\Memo.exe"
  CreateShortcut "$DESKTOP\Memo.lnk" "$INSTDIR\Memo.exe"
  ; «Abrir con › Memo» para los mazos, sin quitarle los archivos a Anki.
  WriteRegStr HKCU "Software\Classes\Memo.mazo" "" "Mazo de tarjetas"
  WriteRegStr HKCU "Software\Classes\Memo.mazo\shell\open\command" "" '"$INSTDIR\Memo.exe" "%1"'
  WriteRegStr HKCU "Software\Classes\.apkg\OpenWithProgids" "Memo.mazo" ""
  WriteRegStr HKCU "Software\Classes\.colpkg\OpenWithProgids" "Memo.mazo" ""
  !define U "Software\Microsoft\Windows\CurrentVersion\Uninstall\Memo"
  WriteRegStr HKCU "${U}" "DisplayName" "Memo"
  WriteRegStr HKCU "${U}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${U}" "DisplayIcon" "$INSTDIR\Memo.exe"
  WriteRegStr HKCU "${U}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${U}" "UninstallString" '"$INSTDIR\Desinstalar.exe"'
  WriteRegDWORD HKCU "${U}" "NoModify" 1
  WriteRegDWORD HKCU "${U}" "NoRepair" 1
  ${GetSize} "$INSTDIR" "/S=0K" $0 $1 $2
  WriteRegDWORD HKCU "${U}" "EstimatedSize" $0
SectionEnd
Section Uninstall
  !insertmacro CERRADO
  RMDir /r "$INSTDIR\jre"
  RMDir /r "$INSTDIR\app"
  RMDir /r "$INSTDIR\voces"
  RMDir /r "$INSTDIR\ocr"
  RMDir /r "$INSTDIR\licencias"
  Delete "$INSTDIR\Memo.exe"
  Delete "$INSTDIR\Desinstalar.exe"
  RMDir "$INSTDIR"
  Delete "$SMPROGRAMS\Memo.lnk"
  Delete "$DESKTOP\Memo.lnk"
  DeleteRegKey HKCU "Software\Classes\Memo.mazo"
  DeleteRegValue HKCU "Software\Classes\.apkg\OpenWithProgids" "Memo.mazo"
  DeleteRegValue HKCU "Software\Classes\.colpkg\OpenWithProgids" "Memo.mazo"
  DeleteRegKey HKCU "${U}"
SectionEnd
