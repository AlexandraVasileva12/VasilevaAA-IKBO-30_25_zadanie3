"""Тесты ассемблера УВМ."""

import importlib
import os
import sys
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.join(TESTS_DIR, "..")
sys.path.insert(0, os.path.join(ROOT_DIR, "src"))

assembler = importlib.import_module("assembler")
isa = importlib.import_module("isa")

SPEC_FIELDS = [
    "A=32, B=303",
    "A=24, B=44",
    "A=7, B=72",
    "A=104, B=999",
]


def read_program(name):
    """Прочитать файл программы из папки programs."""
    path = os.path.join(ROOT_DIR, "programs", name)
    with open(path, encoding="utf-8") as file:
        return file.read()


class FieldsTest(unittest.TestCase):
    """Проверка промежуточного представления (этап 1)."""

    def test_spec_fields(self):
        """Поля команд совпадают с тестами из спецификации."""
        program = assembler.assemble_text(read_program("spec_test.asm"))
        self.assertEqual([i.fields() for i in program], SPEC_FIELDS)

    def test_comments_and_case(self):
        """Комментарии, пустые строки и регистр букв не мешают."""
        program = assembler.assemble_text("; c\n\n  LOAD_CONST 0x10 ; x\n")
        self.assertEqual(program, [isa.Instruction(32, 16)])

    def test_unknown_command(self):
        """Неизвестная мнемоника - ошибка."""
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("jump 1")

    def test_wrong_args(self):
        """Неверное число аргументов - ошибка."""
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("add 1, 2")
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("add")

    def test_out_of_range(self):
        """Значение, не помещающееся в поле B, - ошибка."""
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("load 128")
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("load_const -1")

    def test_not_a_number(self):
        """Аргумент должен быть числом."""
        with self.assertRaises(assembler.AssemblerError):
            assembler.assemble_text("store abc")


if __name__ == "__main__":
    unittest.main()
