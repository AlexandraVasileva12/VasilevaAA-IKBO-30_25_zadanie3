#!/bin/sh
# Запуск: ./run.sh asm <source.asm> <out.bin> [--test]
#         ./run.sh test
DIR=$(dirname "$0")
case "$1" in
    asm) shift; python3 "$DIR/src/assembler.py" "$@" ;;
    test) python3 -m unittest discover -s "$DIR/tests" -v ;;
    *) echo "Использование: ./run.sh asm|test [аргументы]"; exit 1 ;;
esac
