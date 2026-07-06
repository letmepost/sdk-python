from enum import Enum


class TargetOptionsType3Privacy(str, Enum):
    MUTUAL_FOLLOW_FRIEND = "mutual_follow_friend"
    PUBLIC_TO_EVERYONE = "public_to_everyone"
    SELF_ONLY = "self_only"

    def __str__(self) -> str:
        return str(self.value)
