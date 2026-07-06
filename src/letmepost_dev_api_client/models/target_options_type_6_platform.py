from enum import Enum


class TargetOptionsType6Platform(str, Enum):
    INSTAGRAM = "instagram"

    def __str__(self) -> str:
        return str(self.value)
