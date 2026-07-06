from enum import Enum


class TargetOptionsType7Platform(str, Enum):
    LINKEDIN = "linkedin"

    def __str__(self) -> str:
        return str(self.value)
