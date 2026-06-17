from enum import Enum


class TargetOptionsType4Platform(str, Enum):
    FACEBOOK = "facebook"

    def __str__(self) -> str:
        return str(self.value)
