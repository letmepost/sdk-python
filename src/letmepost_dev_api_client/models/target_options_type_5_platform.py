from enum import Enum


class TargetOptionsType5Platform(str, Enum):
    INSTAGRAM = "instagram"

    def __str__(self) -> str:
        return str(self.value)
