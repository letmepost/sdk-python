from enum import Enum


class ErrorCode(str, Enum):
    IDEMPOTENCY_CONFLICT = "idempotency_conflict"
    INTERNAL_ERROR = "internal_error"
    NOT_FOUND = "not_found"
    PLATFORM_AUTH_FAILED = "platform_auth_failed"
    PLATFORM_NOT_ENABLED = "platform_not_enabled"
    PLATFORM_REJECTED = "platform_rejected"
    PLATFORM_UNAVAILABLE = "platform_unavailable"
    PREFLIGHT_FAILED = "preflight_failed"
    QUOTA_EXCEEDED = "quota_exceeded"
    RATE_LIMITED = "rate_limited"
    UNAUTHENTICATED = "unauthenticated"
    UNAUTHORIZED = "unauthorized"
    VALIDATION_FAILED = "validation_failed"

    def __str__(self) -> str:
        return str(self.value)
