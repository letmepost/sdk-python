from enum import Enum


class ConnectDescriptorResponseState(str, Enum):
    PENDING = "pending"
    STABLE = "stable"
    TRIAL = "trial"

    def __str__(self) -> str:
        return str(self.value)
