from enum import Enum


class TargetOptionsType0Platform(str, Enum):
    TWITTER = "twitter"

    def __str__(self) -> str:
        return str(self.value)
