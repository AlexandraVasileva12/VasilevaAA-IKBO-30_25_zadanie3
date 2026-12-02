@echo off
rem Usage: run.bat asm  <source.asm> <out.bin> [--test]
rem        run.bat run  <prog.bin> <dump.xml> <START:END>
rem        run.bat test
if "%1"=="asm" goto asm
if "%1"=="run" goto run
if "%1"=="test" goto test
echo Usage: run.bat asm^|run^|test [arguments]
exit /b 1

:asm
python "%~dp0src\assembler.py" %2 %3 %4
exit /b %errorlevel%

:run
python "%~dp0src\interpreter.py" %2 %3 %4
exit /b %errorlevel%

:test
python -m unittest discover -s "%~dp0tests" -v
exit /b %errorlevel%
