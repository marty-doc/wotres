@echo off
setlocal
if exist "C:\Python27\python.exe" (
  "C:\Python27\python.exe" "%~dp0bigworld_model_editor.py"
) else (
  python "%~dp0bigworld_model_editor.py"
)
