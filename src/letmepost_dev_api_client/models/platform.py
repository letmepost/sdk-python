from enum import Enum


class Platform(str, Enum):
    BLUESKY = "bluesky"
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    PINTEREST = "pinterest"
    THREADS = "threads"
    TWITTER = "twitter"

    def __str__(self) -> str:
        return str(self.value)
