from enum import Enum


class TargetOptionsType3Platform(str, Enum):
    BLUESKY = "bluesky"

    def __str__(self) -> str:
        return str(self.value)
