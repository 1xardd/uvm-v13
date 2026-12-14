"""Кодирование команд УВМ Варианта 13."""

from src.constants import (
    OP_LD, OP_RD, OP_WR, OP_ROR,
    CMD_SIZE_3, CMD_SIZE_5,
    MAX_REG, MAX_CONST, MAX_ADDR,
    MASK_OPCODE,
)


def _to_le_bytes(value: int, size: int) -> bytes:
    """Переводит число в little-endian байты."""
    return value.to_bytes(size, byteorder="little")


def encode_ld(reg: int, const: int) -> bytes:
    """Кодирует LD (3 байта)."""
    word = OP_LD | (reg << 6) | (const << 12)
    return _to_le_bytes(word, CMD_SIZE_3)


def encode_rd(addr: int, reg: int) -> bytes:
    """Кодирует RD (5 байт)."""
    word = OP_RD | (addr << 6) | (reg << 34)
    return _to_le_bytes(word, CMD_SIZE_5)


def encode_wr(addr: int, reg: int) -> bytes:
    """Кодирует WR (5 байт)."""
    word = OP_WR | (addr << 6) | (reg << 34)
    return _to_le_bytes(word, CMD_SIZE_5)


def encode_ror(res: int, op1: int, ptr: int) -> bytes:
    """Кодирует ROR (3 байта)."""
    word = OP_ROR | (res << 6) | (op1 << 12) | (ptr << 18)
    return _to_le_bytes(word, CMD_SIZE_3)
def decode_command(raw: bytes) -> dict:
    """Декодирует байты команды в промежуточное представление."""
    if len(raw) not in (CMD_SIZE_3, CMD_SIZE_5):
        raise ValueError("Неверный размер команды")
    word = int.from_bytes(raw, byteorder="little")
    opcode = word & MASK_OPCODE
    if opcode == OP_LD:
        return _decode_ld(word)
    if opcode == OP_RD:
        return _decode_rd(word)
    if opcode == OP_WR:
        return _decode_wr(word)
    if opcode == OP_ROR:
        return _decode_ror(word)
    raise ValueError(f"Неизвестный опкод: {opcode}")


def _decode_ld(word: int) -> dict:
    """Декодирует LD."""
    return {
        "op": "ld",
        "A": OP_LD,
        "B": (word >> 6) & MAX_REG,
        "C": (word >> 12) & MAX_CONST,
    }


def _decode_rd(word: int) -> dict:
    """Декодирует RD."""
    return {
        "op": "rd",
        "A": OP_RD,
        "B": (word >> 6) & MAX_ADDR,
        "C": (word >> 34) & MAX_REG,
    }


def _decode_wr(word: int) -> dict:
    """Декодирует WR."""
    return {
        "op": "wr",
        "A": OP_WR,
        "B": (word >> 6) & MAX_ADDR,
        "C": (word >> 34) & MAX_REG,
    }


def _decode_ror(word: int) -> dict:
    """Декодирует ROR."""
    return {
        "op": "ror",
        "A": OP_ROR,
        "B": (word >> 6) & MAX_REG,
        "C": (word >> 12) & MAX_REG,
        "D": (word >> 18) & MAX_REG,
    }