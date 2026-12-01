#!/bin/sh
# Запуск: ./run.sh asm <source.asm> <out.bin> [--test]
#         ./run.sh run <prog.bin> <dump.xml> <START:END>
#         ./run.sh test
DIR=$(dirname "$0")
case "$1" in
    asm) shift; python3 "$DIR/src/assembler.py" "$@" ;;
    run) shift; python3 "$DIR/src/interpreter.py" "$@" ;;
    test) python3 -m unittest discover -s "$DIR/tests" -v ;;
    *) echo "Использование: ./run.sh asm|run|test [аргументы]"; exit 1 ;;
esac
