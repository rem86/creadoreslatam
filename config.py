"""⚙️ CreadoresLatam - Configuración centralizada con Feature Flags"""
import os

# 🎯 FEATURE FLAGS - Control de versiones y características
class ConfigFlags:
    # Versión actual del sistema
    VERSION = "0.2.0"
    
    # Modo de funcionamiento (memoria vs persistencia)
    USE_MEMORY_MODE = int(os.getenv("USE_MEMORY_MODE", "1"))  # True: usar array en memoria, False: SQLite
    
    # Tipo de base de datos a usar
    DB_TYPE = os.getenv("DB_TYPE", "sqlite")  # sqlite | postgresql | memory
    
    # Nombre de la base de datos (solo para SQLite/PostgreSQL)
    DB_NAME = os.getenv("DB_NAME", "creadores.db")
    
    # Puerto del servidor
    PORT = int(os.getenv("PORT", "8000"))
    
    # Nombre del entorno (dev | staging | prod)
    ENVIRONMENT = os.getenv("ENVIRONMENT", "local")
    
    # Habilitar modo demostración (no validar pagos reales)
    DEMO_MODE = int(os.getenv("DEMO_MODE", "1"))  # True: no cobrar realmente, False: cobrar real
    
    # Logs y monitoreo
    DEBUG_LOGS = int(os.getenv("DEBUG_LOGS", "0"))  # Verbose logs si es 1

# ✅ Configurar según flags
if not ConfigFlags.USE_MEMORY_MODE or ConfigFlags.DB_TYPE == "sqlite":
    print(f"🗄️  Modo: SQLite (Persistente)")
elif ConfigFlags.DB_TYPE == "memory":
    print(f"💾 Modo: Memoria RAM (Rápido, no persistente)")
else:
    print(f"🐘 Modo: {ConfigFlags.DB_TYPE} (Requerimientos adicionales)")

# Configuración de producción local optimizada
CONFIG = {
    "debug": ConfigFlags.DEBUG_LOGS,
    "demo_mode": bool(ConfigFlags.DEMO_MODE),
    "version": ConfigFlags.VERSION,
    "environment": ConfigFlags.ENVIRONMENT
}

print(f"🚀 CreadoresLatam API v{CONFIG['version']} | {CONFIG['environment'].upper()}")
print(f"📊 Modo de datos: {'Memoria' if CONFIG['demo_mode'] else 'Persistente (SQLite)'}")
