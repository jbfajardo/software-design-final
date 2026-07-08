from abc import ABC, abstractmethod
from typing import List

# --- Strategy Interface ---
class DataStrategy(ABC):
    @abstractmethod
    def process(self, data: List[int]) -> List[float]:
        pass

# --- Strategy A: Encryption (XOR with hex key 0x004F) ---
class EncryptionStrategy(DataStrategy):
    def __init__(self, key: str = "004F"):
        self.key = int(key, 16)

    def process(self, data: List[int]) -> List[float]:
        return [float(val ^ self.key) for val in data]

# --- Strategy B: Compression (Scale elements by factor 0.85) ---
class CompressionStrategy(DataStrategy):
    def __init__(self, factor: float = 0.85):
        self.factor = factor

    def process(self, data: List[int]) -> List[float]:
        return [round(val * self.factor, 2) for val in data]

# --- Factory Pattern for Service Discovery ---
class StrategyFactory:
    @staticmethod
    def get_strategy(strategy_type: str) -> DataStrategy:
        if strategy_type.upper() == "ENCRYPTION":
            return EncryptionStrategy()
        elif strategy_type.upper() == "COMPRESSION":
            return CompressionStrategy()
        else:
            raise ValueError(f"Unknown strategy type: {strategy_type}")