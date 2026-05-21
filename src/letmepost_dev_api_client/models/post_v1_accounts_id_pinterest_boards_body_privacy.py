from enum import Enum


class PostV1AccountsIdPinterestBoardsBodyPrivacy(str, Enum):
    PROTECTED = "PROTECTED"
    PUBLIC = "PUBLIC"
    SECRET = "SECRET"

    def __str__(self) -> str:
        return str(self.value)
