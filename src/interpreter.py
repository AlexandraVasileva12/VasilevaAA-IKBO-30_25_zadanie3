"""Интерпретатор учебной виртуальной машины (УВМ), вариант 5.

Память команд и данных объединена: это один массив машинных слов.
Программа загружается в память начиная с адреса 0, по одной команде
на ячейку. Выполнение заканчивается, когда счётчик команд выходит
за конец программы. Операнды хранятся на стеке.
"""

import argparse
import sys
import xml.etree.ElementTree as element_tree

from isa import (
    ADD, LOAD, LOAD_CONST, STORE, DecodeError, decode_word, split_words,
)

MEMORY_SIZE = 1 << 13


class VMError(Exception):
    """Ошибка во время выполнения программы на УВМ."""


class Machine:
    """Модель УВМ: память, стек и счётчик команд."""

    def __init__(self, code, memory_size=MEMORY_SIZE):
        """Создать машину и загрузить в память двоичный код программы."""
        words = split_words(code)
        if len(words) > memory_size:
            raise VMError("программа не помещается в память")
        self.memory = [0] * memory_size
        self.memory[:len(words)] = words
        self.program_size = len(words)
        self.stack = []
        self.pc = 0
        self.steps = 0
        self.handlers = {
            LOAD_CONST.opcode: self.load_const,
            LOAD.opcode: self.load,
            STORE.opcode: self.store,
            ADD.opcode: self.add,
        }

    def error(self, message):
        """Создать ошибку выполнения с адресом текущей команды."""
        return VMError(f"адрес {self.pc - 1}: {message}")

    def pop(self):
        """Снять элемент с вершины стека."""
        if not self.stack:
            raise self.error("стек пуст")
        return self.stack.pop()

    def check_address(self, address):
        """Проверить, что адрес лежит внутри памяти."""
        if address < 0 or address >= len(self.memory):
            raise self.error(f"ячейка {address} вне памяти")
        return address

    def load_const(self, arg):
        """Загрузка константы: положить поле B на стек."""
        self.stack.append(arg)

    def load(self, arg):
        """Чтение из памяти: снять адрес, положить mem[адрес + B]."""
        address = self.check_address(self.pop() + arg)
        self.stack.append(self.memory[address])

    def store(self, arg):
        """Запись в память: снять значение и адрес, mem[адрес + B]."""
        value = self.pop()
        address = self.check_address(self.pop() + arg)
        self.memory[address] = value

    def add(self, arg):
        """Сложение: снять x, положить mem[B] + x."""
        value = self.pop()
        self.stack.append(self.memory[arg] + value)

    def step(self):
        """Выполнить одну команду: чтение, декодирование, выполнение."""
        word = self.memory[self.pc]
        self.pc += 1
        try:
            instruction = decode_word(word)
        except DecodeError as error:
            raise self.error(str(error)) from None
        handler = self.handlers.get(instruction.a)
        if handler is None:
            raise self.error(
                f"команда {instruction.spec.mnemonic} не поддерживается")
        handler(instruction.b)
        self.steps += 1

    def run(self):
        """Выполнять команды, пока не закончится программа."""
        while self.pc < self.program_size:
            self.step()


def parse_range(text):
    """Разобрать диапазон адресов вида START:END (включительно)."""
    try:
        start, end = (int(part, 0) for part in text.split(":"))
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"диапазон '{text}' должен иметь вид START:END") from None
    if start < 0 or end < start:
        raise argparse.ArgumentTypeError(f"неверный диапазон '{text}'")
    return start, end


def dump_xml(memory, start, end):
    """Построить XML-документ с содержимым памяти в диапазоне."""
    root = element_tree.Element("memory", start=str(start), end=str(end))
    for address in range(start, end + 1):
        cell = element_tree.SubElement(root, "cell", address=str(address))
        cell.text = str(memory[address])
    element_tree.indent(root)
    return element_tree.tostring(root, encoding="unicode") + "\n"


def run_file(binary, dump, address_range):
    """Выполнить программу из файла и сохранить дамп памяти в XML."""
    with open(binary, "rb") as file:
        machine = Machine(file.read())
    start, end = address_range
    if end >= len(machine.memory):
        raise VMError(f"диапазон дампа выходит за память "
                      f"({len(machine.memory)} ячеек)")
    machine.run()
    with open(dump, "w", encoding="utf-8") as file:
        file.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        file.write(dump_xml(machine.memory, start, end))
    return machine


def parse_args(argv):
    """Разобрать аргументы командной строки интерпретатора."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("binary", help="двоичный файл с программой")
    parser.add_argument("dump", help="файл для дампа памяти (XML)")
    parser.add_argument("range", type=parse_range,
                        help="диапазон адресов дампа, например 1000:1009")
    return parser.parse_args(argv)


def main(argv=None):
    """Точка входа интерпретатора."""
    args = parse_args(argv)
    try:
        machine = run_file(args.binary, args.dump, args.range)
    except (OSError, DecodeError, VMError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"Выполнено команд: {machine.steps}, "
          f"дамп памяти сохранён в {args.dump}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
