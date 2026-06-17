from enum import Enum


class PostStatus(str, Enum):
    CANCELED = "canceled"
    FAILED = "failed"
    PUBLISHED = "published"
    PUBLISHING = "publishing"
    QUEUED = "queued"
    REJECTED = "rejected"
    VALIDATED = "validated"

    def __str__(self) -> str:
        return str(self.value)
