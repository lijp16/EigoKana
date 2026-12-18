@echo off
setlocal DisableDelayedExpansion
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "%~dp0windows\Manage.ps1" -Action Uninstall %*
set "result=%errorlevel%"
if "%~1"=="" pause
exit /b %result%
