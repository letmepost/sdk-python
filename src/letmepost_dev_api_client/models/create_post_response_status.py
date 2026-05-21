from enum import Enum


class CreatePostResponseStatus(str, Enum):
    FAILED = "failed"
    PARTIAL_FAILED = "partial_failed"
    PUBLISHED = "published"
    QUEUED = "queued"

    def __str__(self) -> str:
        return str(self.value)
