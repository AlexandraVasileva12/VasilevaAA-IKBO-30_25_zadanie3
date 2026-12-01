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


SPEC_BYTES = [
    "0xA0, 0x97, 0x00, 0x00",
    "0x18, 0x16, 0x00, 0x00",
    "0x07, 0x24, 0x00, 0x00",
    "0xE8, 0xF3, 0x01, 0x00",
]


class BytesTest(unittest.TestCase):
    """Проверка машинного кода (этап 2)."""

    def test_spec_bytes(self):
        """Байты команд совпадают с тестами из спецификации."""
        program = assembler.assemble_text(read_program("spec_test.asm"))
        result = [isa.format_bytes(i.encode()) for i in program]
        self.assertEqual(result, SPEC_BYTES)

    def test_program_bytes(self):
        """Машинный код программы - склейка кодов команд."""
        program = assembler.assemble_text(read_program("spec_test.asm"))
        code = isa.encode_program(program)
        self.assertEqual(len(code), len(program) * isa.COMMAND_SIZE)
        self.assertEqual(isa.format_bytes(code), ", ".join(SPEC_BYTES))

    def test_max_values(self):
        """Максимальные значения полей кодируются без потерь."""
        code = isa.Instruction(32, (1 << 19) - 1).encode()
        self.assertEqual(code, bytes([0xA0, 0xFF, 0xFF, 0x03]))


if __name__ == "__main__":
    unittest.main()
