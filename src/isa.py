"""Кодирование команд УВМ Варианта 13."""

from src.constants import (
    OP_LD, OP_RD, OP_WR, OP_ROR,
    CMD_SIZE_3, CMD_SIZE_5,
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