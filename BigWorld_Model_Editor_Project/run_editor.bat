@echo off
setlocal

if not defined PYTHON27 set "PYTHON27=C:\Python27\python.exe"

if not exist "%PYTHON27%" (
  echo ERROR: Python 2.7 interpreter was not found:
  echo   %PYTHON27%
  echo.
  echo Install Python 2.7.18 or set the PYTHON27 environment variable
  echo to the full path of python.exe.
  exit /b 1
)

"%PYTHON27%" "%~dp0bigworld_model_editor.py"
exit /b %ERRORLEVEL%
