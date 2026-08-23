"""
Módulo para configuração e inicialização do modelo YOLO.

Este módulo fornece funções para carregar o modelo YOLO
e gerenciar as configurações do projeto.
"""

from pathlib import Path
from ultralytics import YOLO
from src.config import settings

def detect_image(image_path: str) -> None:
    """Roda detecção de objetos numa imagem usando modelo YOLO configurado no .env"""

    model = YOLO(settings.model_name)

    results = model.predict(
        source=image_path,
        conf=settings.confidence_threshold,
        device=settings.device
    )

    output_dir = Path(settings.outputs_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for result in results:
        save_path = output_dir / f"detected_{Path(image_path).name}"
        result.save(filename=str(save_path))
        print(f"Resultado salvo em: {save_path}")

        for box in result.boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])
            print(f" - Detectado: {class_name} (confiança: {confidence:.2f})")

if __name__ == "__main__":
    detect_image("data/raw/car-5020870_1280.jpg")
