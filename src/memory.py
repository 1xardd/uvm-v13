"""Модель памяти УВМ Варианта 13 и выгрузка дампа в XML."""

import xml.etree.ElementTree as ET
from src.constants import DEFAULT_MEM_SIZE, MIN_ADDR


class UvmMemory:
    """Раздельная память команд и данных."""

    def __init__(self, size: int = DEFAULT_MEM_SIZE) -> None:
        self.data = [0] * size
        self.program = bytearray()

    def load_program(self, raw: bytes) -> None:
        """Загружает машинный код в память команд."""
        self.program = bytearray(raw)

    def dump_xml(self, path: str, start: int, end: int) -> None:
        """Сохраняет диапазон памяти данных в XML."""
        root = ET.Element("memory")
        for addr in range(start, end + 1):
            if MIN_ADDR <= addr < len(self.data):
                cell = ET.SubElement(
                    root, "cell", address=str(addr)
                )
                cell.text = str(self.data[addr])
        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")
        tree.write(
            path, encoding="utf-8", xml_declaration=True
        )