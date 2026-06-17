from enum import Enum


class TargetOptionsType2Platform(str, Enum):
    THREADS = "threads"

    def __str__(self) -> str:
        return str(self.value)
