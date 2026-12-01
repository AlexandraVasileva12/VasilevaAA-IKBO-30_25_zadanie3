@echo off
chcp 65001 >nul
rem Запуск: run.bat asm ^<source.asm^> ^<out.bin^> [--test]
rem         run.bat run ^<prog.bin^> ^<dump.xml^> ^<START:END^>
rem         run.bat test
if "%1"=="asm" goto asm
if "%1"=="run" goto run
if "%1"=="test" goto test
echo Использование: run.bat asm^|run^|test [аргументы]
exit /b 1

:asm
shift
python "%~dp0src\assembler.py" %1 %2 %3
exit /b %errorlevel%

:run
shift
python "%~dp0src\interpreter.py" %1 %2 %3
exit /b %errorlevel%

:test
python -m unittest discover -s "%~dp0tests" -v
exit /b %errorlevel%
