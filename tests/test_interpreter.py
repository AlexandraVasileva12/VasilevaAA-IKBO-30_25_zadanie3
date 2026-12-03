"""Тесты интерпретатора УВМ."""

import importlib
import os
import sys
import tempfile
import unittest
import xml.etree.ElementTree as element_tree

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.join(TESTS_DIR, "..")
sys.path.insert(0, os.path.join(ROOT_DIR, "src"))

assembler = importlib.import_module("assembler")
interpreter = importlib.import_module("interpreter")
isa = importlib.import_module("isa")


def run_source(text):
    """Ассемблировать текст программы и выполнить его на УВМ."""
    code = isa.encode_program(assembler.assemble_text(text))
    machine = interpreter.Machine(code)
    machine.run()
    return machine


def run_program(name):
    """Ассемблировать и выполнить программу из папки programs."""
    path = os.path.join(ROOT_DIR, "programs", name)
    with open(path, encoding="utf-8") as file:
        return run_source(file.read())


class DecodeTest(unittest.TestCase):
    """Перевод машинного кода обратно в промежуточное представление."""

    def test_round_trip(self):
        """decode_word(encode(x)) == x для всех тестов спецификации."""
        text = "load_const 303\nload 44\nstore 72\nadd 999\n"
        program = assembler.assemble_text(text)
        words = isa.split_words(isa.encode_program(program))
        self.assertEqual([isa.decode_word(w) for w in words], program)

    def test_bad_opcode(self):
        """Неизвестный код операции - ошибка."""
        with self.assertRaises(isa.DecodeError):
            isa.decode_word(1)

    def test_bad_size(self):
        """Длина кода должна быть кратна 4 байтам."""
        with self.assertRaises(isa.DecodeError):
            isa.split_words(b"\x20\x00\x00")


class MemoryTest(unittest.TestCase):
    """Загрузка константы, чтение и запись в память (этап 3)."""

    def test_program_in_memory(self):
        """Программа лежит в общей памяти с адреса 0."""
        machine = run_source("load_const 303")
        self.assertEqual(machine.memory[0], 32 | (303 << 7))
        self.assertEqual(machine.stack, [303])

    def test_store_and_load(self):
        """Запись и чтение используют адрес со стека плюс смещение."""
        machine = run_source(
            "load_const 2000\nload_const 77\nstore 5\n"
            "load_const 2000\nload 5\n")
        self.assertEqual(machine.memory[2005], 77)
        self.assertEqual(machine.stack, [77])

    def test_copy_array(self):
        """Программа копирования массива."""
        machine = run_program("copy_array.asm")
        expected = [11, 22, 33, 44, 55]
        self.assertEqual(machine.memory[1000:1005], expected)
        self.assertEqual(machine.memory[1100:1105], expected)

    def test_empty_stack(self):
        """Снятие с пустого стека - ошибка."""
        with self.assertRaises(interpreter.VMError):
            run_source("store 0")

    def test_out_of_memory(self):
        """Обращение за пределы памяти - ошибка."""
        with self.assertRaises(interpreter.VMError):
            run_source("load_const 9000\nload 0")


class AluTest(unittest.TestCase):
    """Команда сложения (этап 4)."""

    def test_add(self):
        """add B снимает x и кладёт mem[B] + x."""
        machine = run_source(
            "load_const 3000\nload_const 40\nstore 0\n"
            "load_const 2\nadd 3000\n")
        self.assertEqual(machine.stack, [42])

    def test_add_program(self):
        """Тестовая программа сохраняет суммы в память."""
        machine = run_program("add_test.asm")
        self.assertEqual(machine.memory[1200:1203], [42, 125, 130])
        self.assertEqual(machine.stack, [])

    def test_add_empty_stack(self):
        """Сложение без операнда на стеке - ошибка."""
        with self.assertRaises(interpreter.VMError):
            run_source("add 1000")


VECTOR_NUMBER = 148
VECTOR_CASES = [
    ("vector_add.asm", 1000, 1100,
     [3, 14, 15, 92, 65, 35, 89, 79, 32, 38]),
    ("example1.asm", 1000, 1010, list(range(10))),
    ("example2.asm", 2000, 3000, [1000 * k for k in range(1, 11)]),
    ("example3.asm", 4000, 8000,
     [524287, 0, 1, 100000, 148, 7, 77, 777, 7777, 77777]),
]


class VectorTaskTest(unittest.TestCase):
    """Тестовая задача и примеры: вектор + 148 (этап 5)."""

    def test_vector_programs(self):
        """Новый вектор равен исходному плюс 148 поэлементно."""
        for name, src, dst, data in VECTOR_CASES:
            with self.subTest(program=name):
                machine = run_program(name)
                size = len(data)
                expected = [x + VECTOR_NUMBER for x in data]
                self.assertEqual(machine.memory[src:src + size], data)
                self.assertEqual(machine.memory[dst:dst + size], expected)


class DumpTest(unittest.TestCase):
    """Дамп памяти в формате XML."""

    def test_dump_xml(self):
        """Дамп содержит ячейки выбранного диапазона."""
        xml_text = interpreter.dump_xml([5, 6, 7, 8], 1, 2)
        root = element_tree.fromstring(xml_text)
        cells = [(c.get("address"), c.text) for c in root]
        self.assertEqual(cells, [("1", "6"), ("2", "7")])

    def test_run_file(self):
        """Полный цикл: бинарный файл -> выполнение -> XML-файл."""
        with tempfile.TemporaryDirectory() as tmp:
            binary = os.path.join(tmp, "prog.bin")
            dump = os.path.join(tmp, "dump.xml")
            source = os.path.join(ROOT_DIR, "programs", "copy_array.asm")
            assembler.assemble_file(source, binary)
            interpreter.run_file(binary, dump, (1100, 1104))
            root = element_tree.parse(dump).getroot()
        self.assertEqual([c.text for c in root],
                         ["11", "22", "33", "44", "55"])

    def test_parse_range(self):
        """Диапазон задаётся как START:END."""
        self.assertEqual(interpreter.parse_range("10:20"), (10, 20))
        with self.assertRaises(Exception):
            interpreter.parse_range("20:10")


if __name__ == "__main__":
    unittest.main()
