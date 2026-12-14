"""Ассемблер УВМ Варианта 13."""

import sys
from src.constants import (
    OP_LD, OP_RD, OP_WR, OP_ROR,
    MAX_REG, MAX_CONST, MAX_ADDR,
)
from src.isa import (
    encode_ld, encode_rd, encode_wr, encode_ror,
)


def _check_range(value: int, max_val: int) -> None:
    """Проверяет допустимость значения."""
    if value < 0 or value > max_val:
        raise ValueError(f"Значение {value} вне 0..{max_val}")


def _parse_ld(args: list) -> dict:
    """Разбирает команду LD."""
    _check_range(args[0], MAX_REG)
    _check_range(args[1], MAX_CONST)
    return {"op": "ld", "A": OP_LD, "B": args[0], "C": args[1]}


def _parse_rd(args: list) -> dict:
    """Разбирает команду RD."""
    _check_range(args[0], MAX_ADDR)
    _check_range(args[1], MAX_REG)
    return {"op": "rd", "A": OP_RD, "B": args[0], "C": args[1]}


def _parse_wr(args: list) -> dict:
    """Разбирает команду WR."""
    _check_range(args[0], MAX_ADDR)
    _check_range(args[1], MAX_REG)
    return {"op": "wr", "A": OP_WR, "B": args[0], "C": args[1]}


def _parse_ror(args: list) -> dict:
    """Разбирает команду ROR."""
    for val in args:
        _check_range(val, MAX_REG)
    return {"op": "ror", "A": OP_ROR,
            "B": args[0], "C": args[1], "D": args[2]}


def parse_line(line: str) -> dict:
    """Разбирает строку ассемблера в словарь."""
    parts = line.strip().split()
    if not parts or parts[0].startswith(";"):
        return {}
    mnemonic = parts[0].lower()
    args = [int(x, 0) for x in parts[1:]]
    if mnemonic == "ld":
        return _parse_ld(args)
    if mnemonic == "rd":
        return _parse_rd(args)
    if mnemonic == "wr":
        return _parse_wr(args)
    if mnemonic == "ror":
        return _parse_ror(args)
    raise ValueError(f"Неизвестная мнемоника: {mnemonic}")


def assemble(text: str) -> list:
    """Транслирует текст в список команд."""
    commands = []
    for line in text.splitlines():
        cmd = parse_line(line)
        if cmd:
            commands.append(cmd)
    return commands


def to_machine(commands: list) -> bytes:
    """Переводит промежуточное представление в машинный код."""
    chunks = []
    for cmd in commands:
        op = cmd["op"]
        if op == "ld":
            chunks.append(encode_ld(cmd["B"], cmd["C"]))
        elif op == "rd":
            chunks.append(encode_rd(cmd["B"], cmd["C"]))
        elif op == "wr":
            chunks.append(encode_wr(cmd["B"], cmd["C"]))
        elif op == "ror":
            chunks.append(encode_ror(
                cmd["B"], cmd["C"], cmd["D"]))
    return b"".join(chunks)


def format_fields(commands: list) -> str:
    """Форматирует поля и значения."""
    lines = []
    for cmd in commands:
        fields = [f"{k}={v}" for k, v in cmd.items() if k != "op"]
        lines.append(f"{cmd['op'].upper()}: " + ", ".join(fields))
    return "\n".join(lines)


def main() -> None:
    """Точка входа CLI-ассемблера."""
    src_path = sys.argv[1]
    out_path = sys.argv[2]
    test_mode = "--test" in sys.argv
    with open(src_path, "r", encoding="utf-8") as f:
        commands = assemble(f.read())
    machine = to_machine(commands)
    with open(out_path, "wb") as f:
        f.write(machine)
    print(f"Ассемблировано команд: {len(commands)}")
    if test_mode:
        print(format_fields(commands))
        print(" ".join(f"0x{b:02X}" for b in machine))


if __name__ == "__main__":
    main()