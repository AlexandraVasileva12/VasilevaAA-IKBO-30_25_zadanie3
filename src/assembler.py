"""Ассемблер учебной виртуальной машины (УВМ), вариант 5.

Переводит текст программы на языке ассемблера в промежуточное
представление - список объектов Instruction, а затем в машинный код.
"""

import argparse
import sys

from isa import BY_MNEMONIC, Instruction, encode_program, format_bytes

COMMENT_CHAR = ";"
ARGS_PER_COMMAND = 1


class AssemblerError(Exception):
    """Ошибка в тексте программы на языке ассемблера."""


def parse_number(text, line_no):
    """Перевести строку в целое число (десятичное, 0x.., 0b..)."""
    try:
        return int(text, 0)
    except ValueError:
        raise AssemblerError(
            f"строка {line_no}: '{text}' не является числом") from None


def split_line(line):
    """Убрать комментарий и разбить строку на мнемонику и аргументы."""
    code = line.split(COMMENT_CHAR, 1)[0]
    return code.replace(",", " ").split()


def parse_line(line, line_no):
    """Разобрать строку программы.

    Возвращает Instruction или None, если строка пустая
    или содержит только комментарий.
    """
    parts = split_line(line)
    if not parts:
        return None
    mnemonic, args = parts[0].lower(), parts[1:]
    spec = BY_MNEMONIC.get(mnemonic)
    if spec is None:
        raise AssemblerError(
            f"строка {line_no}: неизвестная команда '{parts[0]}'")
    if len(args) != ARGS_PER_COMMAND:
        raise AssemblerError(
            f"строка {line_no}: команда {mnemonic} принимает "
            f"{ARGS_PER_COMMAND} аргумент")
    value = parse_number(args[0], line_no)
    if value < 0 or value >= spec.arg_limit:
        raise AssemblerError(
            f"строка {line_no}: {spec.arg_name} {value} вне диапазона "
            f"0..{spec.arg_limit - 1}")
    return Instruction(spec.opcode, value)


def assemble_text(text):
    """Перевести текст программы в список команд (промежуточный вид)."""
    program = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        instruction = parse_line(line, line_no)
        if instruction is not None:
            program.append(instruction)
    return program


def print_bytes(program):
    """Вывести машинный код каждой команды в байтовом формате."""
    for instruction in program:
        print(f"{instruction.spec.mnemonic:<10} "
              f"{format_bytes(instruction.encode())}")


def assemble_file(source, output):
    """Ассемблировать файл source и записать машинный код в output."""
    with open(source, encoding="utf-8") as file:
        program = assemble_text(file.read())
    with open(output, "wb") as file:
        file.write(encode_program(program))
    return program


def parse_args(argv):
    """Разобрать аргументы командной строки ассемблера."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="файл с текстом программы")
    parser.add_argument("output", help="двоичный файл-результат")
    parser.add_argument("--test", action="store_true",
                        help="режим тестирования")
    return parser.parse_args(argv)


def main(argv=None):
    """Точка входа ассемблера."""
    args = parse_args(argv)
    try:
        program = assemble_file(args.source, args.output)
    except (OSError, AssemblerError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    if args.test:
        print_bytes(program)
    print(f"Ассемблировано команд: {len(program)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
