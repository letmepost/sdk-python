from enum import Enum


class WebhookEventType(str, Enum):
    BILLING_DELINQUENT = "billing.delinquent"
    BILLING_PAYMENT_FAILED = "billing.payment_failed"
    BILLING_RECOVERED = "billing.recovered"
    POST_CANCELED = "post.canceled"
    POST_FAILED = "post.failed"
    POST_PUBLISHED = "post.published"
    POST_QUEUED = "post.queued"
    POST_REJECTED = "post.rejected"
    POST_RESCHEDULED = "post.rescheduled"
    POST_VALIDATED = "post.validated"
    QUOTA_EXCEEDED = "quota.exceeded"
    QUOTA_WARNING = "quota.warning"
    SUBSCRIPTION_ACTIVATED = "subscription.activated"
    SUBSCRIPTION_CANCELLED = "subscription.cancelled"
    SUBSCRIPTION_TIER_CHANGED = "subscription.tier_changed"
    TOKEN_EXPIRING = "token.expiring"
    TOKEN_REVOKED = "token.revoked"
    VERSION_DEPRECATED = "version.deprecated"

    def __str__(self) -> str:
        return str(self.value)
