from enum import Enum


class TargetOptionsType3Platform(str, Enum):
    TIKTOK = "tiktok"

    def __str__(self) -> str:
        return str(self.value)
