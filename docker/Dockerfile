FROM nvidia/cuda:12.4.0-devel-ubuntu22.04

# Evita prompts interativos durante instalação de pacotes
ENV DEBIAN_FRONTEND=noninteractive

# Dependências de sistemas que o OpenCV/YOLO costumam precisar
RUN apt-get update && apt-get install -y \
    python3.11 \
    python3.11-venv \
    python3-pip \
    libgl1 \
    libglib2.0-0 \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Faz o python apontar par ao python3.11
RUN update-alternatives --install /usr/bin/python python /usr/bin/python3.11 1

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia primeiro só o requirements, para aproveitar o cache do Docker
COPY requirements.txt .
RUN pip install --no-cache-dir \
    --trusted-host download.pytorch.org \
    --trusted-host files.pythonhosted.org \
    --trusted-host pypi.org \
    -r requirements.txt

# Copia o resto do Projeto
COPY . .

# Comando padrão ao rodar o container
CMD ["python", "main.py"]