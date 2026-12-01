@echo off
rem Запуск: run.bat asm ^<source.asm^> ^<out.bin^> [--test]
rem         run.bat test
if "%1"=="asm" goto asm
if "%1"=="test" goto test
echo Использование: run.bat asm^|test [аргументы]
exit /b 1

:asm
shift
python "%~dp0src\assembler.py" %1 %2 %3
exit /b %errorlevel%

:test
python -m unittest discover -s "%~dp0tests" -v
exit /b %errorlevel%
