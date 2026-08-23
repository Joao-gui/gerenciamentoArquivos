# Gerenciamento de Arquivos

Projeto de detecção de objetos em imagens usando [YOLOv8](https://github.com/ultralytics/ultralytics) (Ultralytics), com suporte a GPU via CUDA.

## Estrutura do projeto

```text
.
├── api/                # API (FastAPI) — em desenvolvimento
│   ├── routes/
│   └── schemas/
├── data/
│   ├── raw/            # imagens de entrada
│   ├── processed/
│   └── external/
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── outputs/            # resultados das detecções
├── src/
│   ├── config.py       # carregamento de configurações via .env
│   └── inference/
│       └── detect_image.py
├── tests/
├── weights/            # pesos do modelo (.pt)
├── main.py
├── requirements.txt
└── enviroment.yml
```

## Configuração

Copie o arquivo de exemplo e ajuste as variáveis conforme necessário:

```bash
cp .env.example .env
```

Variáveis disponíveis:

| Variável                | Descrição                                      | Padrão                |
| ------------------------ | ------------------------------------------------ | ---------------------- |
| `ENV`                  | Ambiente de execução                           | `development`        |
| `DATA_DIR`             | Diretório de dados                              | `data`               |
| `WEIGHTS_DIR`          | Diretório dos pesos do modelo                   | `weights`            |
| `OUTPUT_DIR`           | Diretório de saída das detecções             | `outputs`            |
| `MODEL_NAME`           | Caminho/nome do modelo YOLO                      | `weights/yolov8n.pt` |
| `CONFIDENCE_THRESHOLD` | Limiar de confiança das detecções             | `0.5`                |
| `DEVICE`               | Dispositivo de inferência (`cpu` ou `cuda`) | `cuda`               |
| `API_HOST`             | Host da API                                      | `0.0.0.0`            |
| `API_PORT`             | Porta da API                                     | `8000`               |

## Instalação

### Ambiente local (venv)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Ambiente local (conda)

```bash
conda env create -f enviroment.yml
```

### Docker

Requer uma GPU NVIDIA com [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html) instalado.

```bash
docker build -t gerenciamentoarquivos -f docker/Dockerfile .
docker compose -f docker/docker-compose.yml up
```

## Uso

Rodar a detecção em uma imagem de exemplo:

```bash
python main.py
```

Ou diretamente:

```python
from src.inference.detect_image import detect_image

detect_image("data/raw/minha_imagem.jpg")
```

O resultado (imagem anotada) é salvo em `outputs/`, e as detecções (classe + confiança) são impressas no terminal.

## Status

- [X] Inferência via script (`detect_image.py`)
- [ ] API HTTP (`api/`)
- [ ] Testes automatizados
