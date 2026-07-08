import pytest
from src.auth import generate_token, verify_token
from src.strategies import StrategyFactory, EncryptionStrategy, CompressionStrategy
from src.main import run_pipeline

def test_auth_handshake():
    token = generate_token("senior_engineer_101")
    assert token is not None
    payload = verify_token(token)
    assert payload["sub"] == "senior_engineer_101"

def test_invalid_token():
    assert verify_token("invalid.token.string") == {}

def test_strategies():
    dataset = [100]
    enc = StrategyFactory.get_strategy("ENCRYPTION")
    comp = StrategyFactory.get_strategy("COMPRESSION")
    
    # 100 XOR 0x004F (79) is exactly 43.0
    assert enc.process(dataset) == [43.0]
    # 100 * 0.85 = 85.0
    assert comp.process(dataset) == [85.0]
    assert comp.process(dataset) == [85.0]

def test_factory_invalid():
    with pytest.raises(ValueError):
        StrategyFactory.get_strategy("INVALID")

def test_run_pipeline():
    enc, comp = run_pipeline()
    assert len(enc) == 7
    assert len(comp) == 7