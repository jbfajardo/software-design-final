from src.strategies import StrategyFactory

def run_pipeline():
    dataset = [78, 82, 91, 65, 40, 99, 88]
    
    # Discovery via Factory
    encryption_strat = StrategyFactory.get_strategy("ENCRYPTION")
    compression_strat = StrategyFactory.get_strategy("COMPRESSION")
    
    # Process
    encrypted_res = encryption_strat.process(dataset)
    compressed_res = compression_strat.process(dataset)
    
    print(f"Original:  {dataset}")
    print(f"Encrypted: {encrypted_res}")
    print(f"Compressed:{compressed_res}")
    return encrypted_res, compressed_res

if __name__ == "__main__":
    run_pipeline()