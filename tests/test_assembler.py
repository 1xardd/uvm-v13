"""Тесты ассемблера для УВМ Варианта 13."""

import unittest
from src.assembler import assemble


class TestAssembler(unittest.TestCase):
    """Проверка разбора команд спецификации."""

    def test_ld(self) -> None:
        """LD: A=11, B=21, C=876."""
        cmds = assemble("LD 21 876")
        self.assertEqual(cmds[0], {
            "op": "ld", "A": 11, "B": 21, "C": 876,
        })

    def test_rd(self) -> None:
        """RD: A=0, B=457, C=20."""
        cmds = assemble("RD 457 20")
        self.assertEqual(cmds[0], {
            "op": "rd", "A": 0, "B": 457, "C": 20,
        })

    def test_wr(self) -> None:
        """WR: A=33, B=658, C=8."""
        cmds = assemble("WR 658 8")
        self.assertEqual(cmds[0], {
            "op": "wr", "A": 33, "B": 658, "C": 8,
        })

    def test_ror(self) -> None:
        """ROR: A=29, B=30, C=11, D=7."""
        cmds = assemble("ROR 30 11 7")
        self.assertEqual(cmds[0], {
            "op": "ror", "A": 29, "B": 30, "C": 11, "D": 7,
        })


if __name__ == "__main__":
    unittest.main()