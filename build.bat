@echo off
uv run pyinstaller --onefile --paths src src/dnd_cli/main.py --hidden-import=tabulate --copy-metadata=tabulate src/dnd_cli/main.py
if %errorlevel% neq 0 exit /b
dist\main.exe
pause