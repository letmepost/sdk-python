from enum import Enum


class ConnectDescriptorResponseState(str, Enum):
    LIVE = "live"
    PENDING = "pending"
    TRIAL = "trial"

    def __str__(self) -> str:
        return str(self.value)
