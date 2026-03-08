# 🐳 CreadoresLatam - Dockerfile optimizado para producción ligera
FROM python:3.11-slim@sha256:c7a9c0b3b8e4d3f2e1a0b9c8d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7

# 🚀 Optimizaciones de seguridad y rendimiento
RUN apt-get update && apt-get install -y \
    curl \
    ca-certificates \
    gnupg \
    wget \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 📦 Instalar dependencias básicas
COPY requirements-mercado.txt .
RUN pip install --no-cache-dir -r requirements-mercado.txt

# 💳 Opcional: MercadoPago SDK (comentado hasta producción real)
# COPY requirements-mercado-full.txt .
# RUN pip install --no-cache-dir -r requirements-mercado-full.txt

# 📝 Copiar código de la aplicación
COPY . .

# 🔧 Configurar variables de entorno por defecto
ENV USE_MEMORY_MODE=1 \
    DB_TYPE=sqlite \
    DEMO_MODE=1 \
    ENVIRONMENT=local \
    PORT=8000

# 🚀 Comando de ejecución optimizado
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "${PORT:-8000}", "--workers", "1"]
