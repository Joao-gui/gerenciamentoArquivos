import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv() # carrega as variáveis do .env pro ambiente

@dataclass
class Settings:
    """Configurações da aplicação carregadas do arquivo .env."""

    env: str
    data_dir: str
    weights_dir: str
    outputs_dir: str
    model_name: str
    confidence_threshold: float
    device: str
    api_host: str
    api_port: int

def load_settings() -> Settings:
    """Configurações da aplicação carregadas do arquivo .env."""

    return Settings(
        env=os.getenv("ENV", "development"),
        data_dir=os.getenv("DATA_DIR", "data"),
        weights_dir=os.getenv("WEIGHTS_DIR", "weights"),
        outputs_dir=os.getenv("OUTPUTS_DIR", "outputs"),
        model_name=os.getenv("MODEL_NAME", "yolov8n.pt"),
        confidence_threshold=float(os.getenv("CONFIDENCE_THRESHOLD", "0.5")),
        device=os.getenv("DEVICE", "cpu"),
        api_host=os.getenv("API_HOST", "0.0.0.0"),
        api_port=int(os.getenv("API_PORT", "8000")),
    )

settings = load_settings()
