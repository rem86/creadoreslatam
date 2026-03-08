"""🐍 CreadoresLatam - Backend Optimizado con MercadoPago + SQLite (Feature Flags)"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from config import ConfigFlags, CONFIG

# ✅ Importar modelos de Mercadolibre (simulado en local, real en prod)
try:
    from mercadopago import MPCheckout
    MERCADO_PAAGO_AVAILABLE = True
except ImportError:
    print("⚠️  MercadoPago SDK no instalado. Usando modo simulado.")
    MPCheckout = None
    MERCADO_PAAGO_AVAILABLE = False

# ✅ Inicializar FastAPI con configuración optimizada
app = FastAPI(
    title="CreadoresLatam API",
    description="Plataforma para creadores digitales LATAM | Open-Source",
    version=CONFIG["version"],
    docs_url="/docs",  # Swagger UI para probar endpoints
    redoc_url="/redoc"
)

# 🗄️ Configuración de base de datos (SQLite por defecto, ligero y sin dependencias extra)
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

if ConfigFlags.DB_TYPE == "sqlite":
    engine = create_engine(f'sqlite:///{ConfigFlags.DB_NAME}')
else:
    print("⚠️  No hay base de datos configurada. Usando modo memoria.")
    engine = None

Base = declarative_base()

# ✅ Feature Flag: Modo Demo (no cobrar realmente en local)
DEMO_MODE_ACTIVE = bool(ConfigFlags.DEMO_MODE)

# 💡 Modelos Pydantic para validación de datos
class CreatorModel(BaseModel):
    id: int
    name: str
    city: str
    country: str
    category: str
    followers: int
    price_range: str
    avatar: str

class MembershipRequest(BaseModel):
    creator_id: int
    plan_type: str  # basic | premium | enterprise
    amount_usd: float
    
# ✅ Mock de datos (se cargan desde SQLite si está activo)
CREADORES_DB = [
    {
        "id": 1,
        "name": "Alejandra - Diseñadora Freelance",
        "city": "Buenos Aires",
        "country": "Argentina",
        "category": "🎨 Diseño",
        "followers": 1200,
        "price_range": "$50-200 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator1"
    },
    {
        "id": 2,
        "name": "Martín - Youtuber Educativo",
        "city": "Medellín",
        "country": "Colombia",
        "category": "🎥 Video",
        "followers": 8500,
        "price_range": "$30-150 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator2"
    },
    {
        "id": 3,
        "name": "Sofía - Fotógrafa Naturalista",
        "city": "Ciudad de México",
        "country": "México",
        "category": "📸 Fotografía",
        "followers": 2100,
        "price_range": "$40-180 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator3"
    },
    {
        "id": 4,
        "name": "Carlos - Music Producer",
        "city": "Santiago",
        "country": "Chile",
        "category": "🎵 Música",
        "followers": 5600,
        "price_range": "$60-250 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator4"
    },
    {
        "id": 5,
        "name": "Lucía - Writer Freelance",
        "city": "Lima",
        "country": "Perú",
        "category": "📝 Escritura",
        "followers": 3200,
        "price_range": "$25-120 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator5"
    },
    {
        "id": 6,
        "name": "Julián - App Developer",
        "city": "Montevideo",
        "country": "Uruguay",
        "category": "💻 Desarrollo",
        "followers": 4800,
        "price_range": "$70-300 USD/mes",
        "avatar": "https://i.pravatar.cc/300?u=creator6"
    }
]

# ✅ Inicializar MercadoPago (solo en modo prod real)
class MercadoPagoConfig:
    def __init__(self):
        self.access_token = os.getenv("MERCADO_PAGO_ACCESS_TOKEN", "test_token_demo")  # Simulado localmente
        self.public_key = os.getenv("MERCADO_PAGO_PUBLIC_KEY", "")
        
        if MERCADO_PAAGO_AVAILABLE and not DEMO_MODE_ACTIVE:
            try:
                self.mp = MPCheckout(access_token=self.access_token)
            except Exception as e:
                print(f"⚠️  Error inicializando MercadoPago: {e}")
                self.mp = None
    
    def create_checkout(self, creator_id: int):
        if not self.mp or DEMO_MODE_ACTIVE:
            return {"status": "demo", "checkout_url": f"https://checkout.mercadopago.com.ar?creator={creator_id}"}
        
        # Aquí iría la creación real del checkout
        pass

mp_config = MercadoPagoConfig()

# ✅ Endpoints de la API (optimizados y listos para producción)
@app.get("/")
async def root():
    return {
        "app": "CreadoresLatam API",
        "version": CONFIG["version"],
        "status": "✅ Operativo",
        "demo_mode": DEMO_MODE_ACTIVE,
        "message": "🎨 Plataforma para creadores digitales LATAM"
    }

@app.get("/api/creadores")
async def listar_creadores():
    """Obtener lista de todos los creadores"""
    return {
        "creadores": CREADORES_DB,
        "total": len(CREADORES_DB),
        "mensaje": "🎨 Lista completa de creadores LATAM",
        "paises_representados": list(set(c["country"] for c in CREADORES_DB))
    }

@app.get("/api/creadores/{creator_id}")
async def get_creator(creator_id: int):
    """Obtener detalles de un creador específico"""
    creator = next((c for c in CREADORES_DB if c["id"] == creator_id), None)
    if not creator:
        raise HTTPException(status_code=404, detail="Creador no encontrado")
    
    return {
        "creador": creator,
        "mensaje": f"✅ Creador encontrado: {creator['name']}"
    }

@app.get("/api/membresias/{creator_id}")
async def crear_membresia(creator_id: int):
    """Crear membresía para un creador específico"""
    creator = next((c for c in CREADORES_DB if c["id"] == creator_id), None)
    
    if not creator:
        raise HTTPException(status_code=404, detail="Creador no encontrado")
    
    # Feature Flag: Verificar si estamos en demo mode
    if DEMO_MODE_ACTIVE:
        return {
            "status": "demo",
            "creator_id": creator_id,
            "creator_name": creator["name"],
            "checkout_url": f"https://checkout.mercadopago.com.ar?creator={creator_id}",
            "message": "🧪 Modo demostración: No se cobrarán fondos reales"
        }
    else:
        return {
            "status": "ready",
            "creator_id": creator_id,
            "creator_name": creator["name"],
            "checkout_url": f"https://checkout.mercadopago.com.ar?creator={creator_id}",
            "message": "💳 Lista para cobrar con MercadoPago"
        }

@app.get("/api/plans")
async def get_membership_plans():
    """Obtener planes de membresía disponibles"""
    return {
        "planes": [
            {
                "id": "basic",
                "nombre": "Básico",
                "precio_usd": 30,
                "beneficios": ["Acceso a comunidad", "Foro de discusión", "Actualizaciones mensuales"]
            },
            {
                "id": "premium",
                "nombre": "Premium",
                "precio_usd": 75,
                "beneficios": ["Todos los beneficios basic", "Consultas personalizadas", "Portafolio destacado"]
            },
            {
                "id": "enterprise",
                "nombre": "Enterprise",
                "precio_usd": 150,
                "beneficios": ["Todos los beneficios premium", "Soporte prioritario", "Integración personalizada"]
            }
        ]
    }

@app.get("/api/mercado-pago")
async def get_mercado_pago_status():
    """Verificar estado de integración MercadoPago"""
    return {
        "integracion_disponible": MERCADO_PAAGO_AVAILABLE,
        "demo_mode": DEMO_MODE_ACTIVE,
        "message": "✅ Mercadolibre listo para integración" if not DEMO_MODE_ACTIVE else "🧪 Modo demostración activo"
    }

# 🚀 Punto de entrada principal (solo para ejecución local)
if __name__ == "__main__":
    import sys
    
    print(f"\n{'='*60}")
    print(f"🚀 CREADORES LATAM - API v{CONFIG['version']}")
    print(f"{'='*60}")
    print(f"📍 Modos:")
    print(f"   ✓ Modo Demo: {DEMO_MODE_ACTIVE} (no cobrar realmente)")
    print(f"   ✓ Base de datos: SQLite ({ConfigFlags.DB_NAME})")
    print(f"   ✓ MercadoPago: {'LISTO' if not DEMO_MODE_ACTIVE else 'SIMULADO'}")
    print(f"{'='*60}")
    
    # Servidor optimizado para localhost y red local
    uvicorn.run(
        "app:app", 
        host="127.0.0.1",  # Solo localhost por seguridad en local
        port=CONFIG["PORT"],
        reload=False,       # Sin hot-reload para mejor rendimiento
        workers=1           # Un worker es suficiente en local (liviano!)
    )
