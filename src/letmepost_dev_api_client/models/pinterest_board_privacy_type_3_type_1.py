from enum import Enum


class PinterestBoardPrivacyType3Type1(str, Enum):
    PROTECTED = "PROTECTED"
    PUBLIC = "PUBLIC"
    SECRET = "SECRET"

    def __str__(self) -> str:
        return str(self.value)
