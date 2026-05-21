from enum import Enum


class WebhookEventType(str, Enum):
    POST_FAILED = "post.failed"
    POST_PUBLISHED = "post.published"
    POST_QUEUED = "post.queued"
    POST_REJECTED = "post.rejected"
    POST_VALIDATED = "post.validated"
    TOKEN_EXPIRING = "token.expiring"
    TOKEN_REVOKED = "token.revoked"
    VERSION_DEPRECATED = "version.deprecated"

    def __str__(self) -> str:
        return str(self.value)
