from enum import Enum


class TargetOptionsType1Platform(str, Enum):
    PINTEREST = "pinterest"

    def __str__(self) -> str:
        return str(self.value)
