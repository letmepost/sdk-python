from enum import Enum


class CreateApiKeyRequestPrefix(str, Enum):
    LMP_LIVE = "lmp_live_"
    LMP_TEST = "lmp_test_"

    def __str__(self) -> str:
        return str(self.value)
