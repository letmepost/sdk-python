from enum import Enum


class PostStatus(str, Enum):
    FAILED = "failed"
    PUBLISHED = "published"
    PUBLISHING = "publishing"
    QUEUED = "queued"
    REJECTED = "rejected"
    VALIDATED = "validated"

    def __str__(self) -> str:
        return str(self.value)
