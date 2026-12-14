"""Интерпретатор УВМ Варианта 13 (Этап 3)."""

import sys
from src.isa import decode_command
from src.memory import UvmMemory
from src.constants import (
    OP_LD, OP_RD, OP_WR, OP_ROR,
    CMD_SIZE_3, CMD_SIZE_5,
    REG_COUNT, MASK_OPCODE,
)


def _cmd_size(opcode: int) -> int:
    """Возвращает размер команды по опкоду."""
    if opcode in (OP_LD, OP_ROR):
        return CMD_SIZE_3
    return CMD_SIZE_5


def _step(cmd: dict, regs: list, mem: UvmMemory) -> None:
    """Выполняет одну декодированную команду."""
    op = cmd["op"]
    if op == "ld":
        regs[cmd["B"]] = cmd["C"]
    elif op == "rd":
        regs[cmd["C"]] = mem.data[cmd["B"]]
    elif op == "wr":
        mem.data[cmd["B"]] = regs[cmd["C"]]
    elif op == "ror":
        raise NotImplementedError("ROR: Этап 4")


def execute(raw: bytes, mem: UvmMemory) -> None:
    """Основной цикл интерпретации."""
    mem.load_program(raw)
    regs = [0] * REG_COUNT
    pc = 0
    while pc < len(mem.program):
        opcode = mem.program[pc] & MASK_OPCODE
        size = _cmd_size(opcode)
        chunk = bytes(mem.program[pc:pc + size])
        if len(chunk) < size:
            break
        cmd = decode_command(chunk)
        _step(cmd, regs, mem)
        pc += size


def main() -> None:
    """Точка входа CLI-интерпретатора."""
    bin_path = sys.argv[1]
    xml_path = sys.argv[2]
    start = int(sys.argv[3])
    end = int(sys.argv[4])
    with open(bin_path, "rb") as f:
        raw = f.read()
    mem = UvmMemory()
    execute(raw, mem)
    mem.dump_xml(xml_path, start, end)
    print(f"Дамп сохранён: {xml_path}")


if __name__ == "__main__":
    main()