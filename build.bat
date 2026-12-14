@echo off
uv run pyinstaller --onefile --paths src src/dnd_cli/main.py --hidden-import=tabulate
if %errorlevel% neq 0 exit /b
dist\main.exe
pause