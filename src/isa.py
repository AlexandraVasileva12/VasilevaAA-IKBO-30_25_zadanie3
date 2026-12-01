"""Система команд учебной виртуальной машины (УВМ), вариант 5.

УВМ стековая. Каждая команда занимает 4 байта и состоит из двух полей:
поле A (биты 0-6) - код операции, поле B (биты 7 и выше) - аргумент.
"""

from dataclasses import dataclass

OPCODE_BITS = 7
COMMAND_SIZE = 4


@dataclass(frozen=True)
class CommandSpec:
    """Описание команды: мнемоника, код операции и ширина поля B."""

    mnemonic: str
    opcode: int
    arg_bits: int
    arg_name: str

    @property
    def arg_limit(self):
        """Вернуть первое недопустимое значение поля B."""
        return 1 << self.arg_bits


LOAD_CONST = CommandSpec("load_const", 32, 19, "константа")
LOAD = CommandSpec("load", 24, 7, "смещение")
STORE = CommandSpec("store", 7, 7, "смещение")
ADD = CommandSpec("add", 104, 13, "адрес")

COMMANDS = (LOAD_CONST, LOAD, STORE, ADD)
BY_MNEMONIC = {spec.mnemonic: spec for spec in COMMANDS}
BY_OPCODE = {spec.opcode: spec for spec in COMMANDS}


@dataclass(frozen=True)
class Instruction:
    """Команда в промежуточном представлении: значения полей A и B."""

    a: int
    b: int

    @property
    def spec(self):
        """Вернуть описание команды по коду операции."""
        return BY_OPCODE[self.a]

    def fields(self):
        """Вернуть поля команды в формате спецификации: A=.., B=..."""
        return f"A={self.a}, B={self.b}"

    def encode(self):
        """Перевести команду в машинный код (4 байта, little-endian)."""
        word = self.a | (self.b << OPCODE_BITS)
        return word.to_bytes(COMMAND_SIZE, "little")


def encode_program(program):
    """Перевести список команд в двоичный машинный код."""
    return b"".join(instruction.encode() for instruction in program)


class DecodeError(Exception):
    """Машинное слово не является корректной командой УВМ."""


def decode_word(word):
    """Перевести машинное слово в промежуточное представление."""
    opcode = word & ((1 << OPCODE_BITS) - 1)
    spec = BY_OPCODE.get(opcode)
    if spec is None:
        raise DecodeError(f"неизвестный код операции {opcode}")
    arg = (word >> OPCODE_BITS) & (spec.arg_limit - 1)
    return Instruction(opcode, arg)


def split_words(code):
    """Разбить двоичный код программы на машинные слова."""
    if len(code) % COMMAND_SIZE:
        raise DecodeError(
            f"размер кода {len(code)} не кратен {COMMAND_SIZE} байтам")
    return [int.from_bytes(code[i:i + COMMAND_SIZE], "little")
            for i in range(0, len(code), COMMAND_SIZE)]


def format_bytes(data):
    """Вывести байты в формате спецификации: 0xA0, 0x97, ..."""
    return ", ".join(f"0x{byte:02X}" for byte in data)
