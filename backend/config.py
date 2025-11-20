from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""
    
    # BSC Configuration
    # 公開テストRPCを使用（自前でノード立て不要）
    BSC_RPC_URL: str = "https://bsc-dataseed.binance.org/"
    
    # BSC20コントラクトアドレス（テスト用: USDT on BSC）
    BSC20_CONTRACT_ADDRESS: str = "0x55d398326f99059fF775485246999027B3197955"
    
    # プロジェクトが受け取るBSCアドレス（ユーザーがBSC20を送る先）
    PROJECT_BSC_RECEIVE_ADDRESS: str = "0x1111111111111111111111111111111111111111"
    
    # 最低支払い量（wei単位、例: 0.1トークン = 100000000000000000）
    MIN_PAYMENT_AMOUNT: int = 100_000_000_000_000_000  # 0.1 token (18 decimals)
    
    # Database
    DATABASE_URL: str = "sqlite:///./qubit_chain.db"
    
    # App port (optional, for documentation)
    APP_PORT: int = 8000
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )


# Global settings instance
settings = Settings()
