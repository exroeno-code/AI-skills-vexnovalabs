@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT_DIR%install.ps1" %*
if errorlevel 1 (
  echo.
  echo Installation failed. Review the error above.
  exit /b 1
)
echo.
echo VEXNOVA AI Skills setup completed.
endlocal
