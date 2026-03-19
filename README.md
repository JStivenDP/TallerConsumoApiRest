# Taller API REST - Django + DRF

Esta solución implementa un CRUD completo para la entidad **Habilidad**, usando Django REST Framework y exposiciones automáticas con `ModelViewSet` + `DefaultRouter`.

## 📦 Endpoints disponibles

- **GET** `/api/habilidades/` — Lista todas las habilidades
- **GET** `/api/habilidades/{id}/` — Obtiene una habilidad por ID
- **POST** `/api/habilidades/` — Crea una nueva habilidad
- **PUT/PATCH** `/api/habilidades/{id}/` — Actualiza una habilidad
- **DELETE** `/api/habilidades/{id}/` — Elimina una habilidad

## 🧪 Swagger (Documentación)

- `http://localhost:8000/swagger/` (UI de Swagger)
- `http://localhost:8000/redoc/` (UI de Redoc)

## 🚀 Ejecutar el proyecto

1. Activar el entorno virtual:

```powershell
.\envs\taller\Scripts\Activate.ps1
```

2. Ejecutar migraciones:

```powershell
python principal\manage.py migrate
```

3. Iniciar el servidor:

```powershell
python principal\manage.py runserver
```

## 🧩 Cliente de consumo (Web)

Hay un cliente simple en `frontend.html` que consume los endpoints:

```text
http://localhost:8000/api/habilidades/
```

Para ejecutar el cliente basta con levantar un simple servidor estático desde la carpeta del proyecto:

```powershell
python -m http.server 8001
```

Y abrir en el navegador:

`http://localhost:8001/frontend.html`

> ✅ El cliente usa `fetch` para mostrar listado, obtener por ID y crear nuevos registros.
