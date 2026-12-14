"""Тесты интерпретатора УВМ Варианта 13."""

import unittest
from src.interpreter import ror32, execute
from src.memory import UvmMemory
from src.isa import encode_ld, encode_wr, encode_ror


class TestInterpreter(unittest.TestCase):
    """Проверка ROR и выполнения команд."""

    def test_ror32(self) -> None:
        """Проверка циклического сдвига."""
        self.assertEqual(ror32(1, 1), 0x80000000)
        self.assertEqual(ror32(0x80000000, 1), 0x40000000)
        self.assertEqual(ror32(5, 0), 5)

    def test_ror_program(self) -> None:
        """Выполнение программы с ROR."""
        raw = b"".join([
            encode_ld(1, 50),
            encode_ld(2, 1),
            encode_ld(3, 51),
            encode_ld(4, 1),
            encode_wr(51, 4),
            encode_ror(1, 2, 3),
        ])
        mem = UvmMemory()
        execute(raw, mem)
        self.assertEqual(mem.data[50], 2147483648)
        self.assertEqual(mem.data[51], 1)


if __name__ == "__main__":
    unittest.main()