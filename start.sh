#!/bin/bash

# 🚀 CreadoresLatam — Script de inicio rápido (local)
# Uso: ./start.sh [puerto opcional]

set -e  # Salir en error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Variables por defecto
PORT=${1:-8000}
ENV=${2:-local}
DEMO_MODE=${3:-1}

echo "=================================================="
echo "🚀 CREADORES LATAM — API v0.2.0"
echo "=================================================="
echo "📍 Modo: $ENV"
echo "💳 Demo Mode: ${DEMO_MODE:-true}"
echo "🔌 Puerto: ${PORT:-8000}"
echo "📊 Base de datos: SQLite (creadores.db)"
echo "=================================================="

# Configurar variables de entorno
export USE_MEMORY_MODE=0
export DB_TYPE=sqlite
export DEMO_MODE=$DEMO_MODE
export ENVIRONMENT=$ENV
export PORT=$PORT

# Verificar instalación básica
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado."
    echo "Instala con: sudo apt install python3 python3-pip"
    exit 1
fi

# Instalar dependencias si falta
if [ ! -d "/usr/local/lib/python3*/dist-packages/fastapi" ] && [ ! -d "/usr/lib/python3/dist-packages/fastapi" ]; then
    echo "📦 Installando dependencias necesarias..."
    pip install fastapi uvicorn python-multipart pydantic 2>/dev/null || true
fi

# Iniciar servidor con Uvicorn (o fallback a Python si no hay uvicorn)
if command -v uvicorn &> /dev/null; then
    echo "🔌 Iniciando servidor FastAPI..."
    uvicorn app:app --host 127.0.0.1 --port "$PORT" --workers 1
else
    echo "⚠️  Uvicorn no instalado. Usando Python nativo (lento, solo para pruebas)..."
    python3 app.py
fi

# Script se detiene automáticamente si el servidor falla
echo ""
echo "✅ Servidor detenido o finalizado."
