# 🎨 CreadoresLatam API — Plataforma para Creadores Digitales LATAM

**Estado:** Desarrollo activo | **Versión:** 0.2.0  
**Stack:** Python + FastAPI + SQLite | **Pago:** MercadoPago (sandbox)  

---

## 🚀 ¿Qué es esto?

Plataforma open-source gratuita para creadores digitales independientes de Latinoamérica. Permite:
- ✅ Gestionar portafolio digital integrado
- ✅ Sistema de membresías comunitarias  
- ✅ Integración con pagos locales (MercadoPago, Yape, Linio)
- ✅ Open-source y control total sobre tu código

---

## 📦 Instalación Rápida (Local Testing)

### **Paso 1: Requisitos previos**
```bash
# Python 3.8+ necesario
python --version  # Debería mostrar 3.8 o superior

# Instalar dependencias
pip install -r requirements.txt
pip install mercadopago-python  # Solo si quieres cobrar REAL (prod)
```

### **Paso 2: Configurar variables de entorno**

Crea un archivo `.env` en la carpeta `backend/`:

```bash
# 🎯 Configuración recomendada para pruebas locales
USE_MEMORY_MODE=0        # 0=SQLite persistente, 1=memoria RAM (más rápido)
DB_TYPE=sqlite           # sqlite | postgresql | memory
DB_NAME=creadores.db     # Nombre de la base de datos SQLite

# 💳 Configuración MercadoPago (sandbox para pruebas gratis)
MERCADO_PAGO_ACCESS_TOKEN=TU_AQUI_TOK_123...    # Generar en desarrollador.mercadopago.com.ar
MERCADO_PAGO_PUBLIC_KEY=TU_PUBLIC_KEY

# 🧪 Modo demostración (NO COBRA FONDOS REALES)
DEMO_MODE=1              # Cambia a 0 solo cuando estés listo para cobrar reales
ENVIRONMENT=local       # local | staging | prod

# 🔒 Seguridad básica
PORT=8000
DEBUG_LOGS=0            # 1 si quieres ver logs detallados (útil para debug)
```

> ⚠️ **Importante:** Mantén `DEMO_MODE=1` mientras pruebas. Cambia a `0` solo cuando sepas que no recibirás cobros inesperados.

### **Paso 3: Ejecutar el servidor**

Opción A (recomendado — uvicorn):
```bash
cd /home/ocrmi/.openclaw/workspace/proyectos/creadores-latam/backend
uvicorn app:app --host 127.0.0.1 --port 8000
```

Opción B (muy simple, sin instalar uvicorn):
```bash
python app.py
```

### **Paso 4: Probar la API**

Abre en tu navegador: `http://localhost:8000/docs`  
Verás todos los endpoints listos para probar:
- ✅ `/api/creadores` — Listar creadores
- ✅ `/api/membresias/{creator_id}` — Crear membresía (sandbox)
- ✅ `/api/plans` — Ver planes disponibles

---

## 🌐 Publicar en Internet Gratis

### **Opción 1: Railway.app (Recomendado)**

Railway ofrece 50 horas gratis al mes (suficiente para MVP).

```bash
# Paso A: Crear repo en GitHub/GitLab
git init
cd /home/ocrmi/.openclaw/workspace/proyectos/creadores-latam/backend
git add .
git commit -m "Primera versión de CreadoresLatam"
# Luego subir a GitHub

# Paso B: Conectar con Railway (https://railway.app)
# 1. Crear cuenta gratuita en railway.app
# 2. Conectar tu repo de GitHub
# 3. Configurar variables de entorno:
#    - USE_MEMORY_MODE=0
#    - DB_TYPE=sqlite
#    - DEMO_MODE=1
# 4. Railway desplegará automáticamente

# Paso C: Cambiar a producción cuando estés listo
DEMO_MODE=0  # Ahora sí cobrar fondos reales (con token de prod)
```

### **Opción 2: Render.com**

Render ofrece plan gratuito para repositorios públicos. Sigue pasos similares a Railway pero en render.com.

### **Opción 3: Vercel (solo frontend estático)**

Si migras el backend a otra infraestructura, puedes subir solo el frontend aquí mismo: `vercel.com/new`.

---

## 🧪 Pruebas Manuales Rápidas

```bash
# Listar creadores
curl http://localhost:8000/api/creadores

# Ver stats
curl http://localhost:8000/api/estadisticas

# Crear membresía (sandbox)
curl -X POST http://localhost:8000/api/membresias/1 \
  -H "Content-Type: application/json" \
  -d '{"creator_id": 1, "plan_type": "basic", "amount_usd": 30}'

# Ver documentación completa
open http://localhost:8000/docs
```

---

## 📊 Endpoints Principales

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/api/creadores` | GET | Listar todos los creadores |
| `/api/creadores/{id}` | GET | Detalles de un creador específico |
| `/api/membresias/{creator_id}` | GET/POST | Crear membresía para un creador |
| `/api/plans` | GET | Ver planes de suscripción disponibles |
| `/api/mercado-pago` | GET | Estado de integración MercadoPago |

---

## 🔒 Seguridad Básica Local

```bash
# Solo escuchar en localhost por seguridad (no expuesto a internet)
uvicorn app:app --host 127.0.0.1 --port 8000

# Si necesitas producción, usa firewall para limitar acceso
# o configura HTTPS con Let's Encrypt (certbot)
```

> ⚠️ **Nunca exponer el backend a internet sin HTTPS y autenticación**  
> Usa `nginx` + `letsencrypt` solo para producción real cuando estés listo.

---

## 📝 Licencia

MIT License — Puedes usar, modificar y distribuir este código libremente.

Contacto: [correo@creadoreslatam.com]

---

## 🤝 Contribuyendo

Si quieres mejorar este proyecto open-source:
1. Fork el repositorio en GitHub
2. Crea una rama con tu cambio (`git checkout -b feature/nuevo-feature`)
3. Haz commit de tus cambios
4. Empuja a la rama y abre un Pull Request

---

## 📞 Soporte

- Discord: [link-disco]  
- Email: [correo@soporte.com]  
- GitHub Issues: [issues-repo-github]

---

**¡Gracias por usar CreadoresLatam! Plataformopen-source para creadores independientes.** 🎨🚀
