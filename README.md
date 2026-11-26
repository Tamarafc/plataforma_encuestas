# Plataforma de Encuestas

Proyecto backend inicial desarrollado con Python y Django para construir una plataforma de gestion de encuestas.

## Requisitos

- Python 3.12 o superior
- PowerShell en Windows, o una terminal equivalente

## Instalacion

Desde la carpeta que contiene `manage.py`, crea y activa el ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```powershell
python -m pip install -r requirements.txt
```

## Ejecucion

Ejecuta las comprobaciones y levanta el servidor de desarrollo:

```powershell
python manage.py check
python manage.py runserver
```

Abre `http://127.0.0.1:8000/` para ver la página de bienvenida.

Para comprobar la página personalizada de error, visita `http://127.0.0.1:8000/ruta-inexistente/`.

## Estructura principal

- `encuestas/`: configuracion y URLs principales del proyecto Django.
- `core/`: aplicacion Django con la vista de bienvenida, las URLs propias y las plantillas HTML.
- `requirements.txt`: dependencias del proyecto.
- `.gitignore`: archivos locales que no deben subirse al repositorio.

## Cómo ejecutar el proyecto

1. Crear y activar un entorno virtual, y luego instalar las dependencias:
   pip install -r requirements.txt
2. Ejecutar en MySQL (por ejemplo, en la pestaña SQL de phpMyAdmin), en este orden:
   - `scripts_sql/01_crear_base_datos.sql`: crea la base de datos.
   - `scripts_sql/02_crear_usuario_permisos.sql`: crea el usuario y sus permisos.
3. Copiar .env.example como .env y completar sus valores:
   Copy-Item .env.example .env
4. Aplicar las migraciones:
   python manage.py migrate
5. Crear un superusuario:
   python manage.py createsuperuser
6. Levantar el servidor y entrar a http://127.0.0.1:8000/admin/:
   python manage.py runserver

   ## CRUD web (Evaluación 3)

CRUD completo con vistas basadas en clases (ListView, DetailView, CreateView, UpdateView y DeleteView) para las 6 entidades. No se omitió ninguna vista, por lo que no hay justificaciones técnicas.

| Entidad | Lista | Crear | Detalle | Editar | Eliminar |
|---|---|---|---|---|---|
| Encuestas | `/encuestas/` | `/encuestas/crear/` | `/encuestas/<id>/` | `/encuestas/<id>/editar/` | `/encuestas/<id>/eliminar/` |
| Preguntas | `/preguntas/` | `/preguntas/crear/` | `/preguntas/<id>/` | `/preguntas/<id>/editar/` | `/preguntas/<id>/eliminar/` |
| Opciones | `/opciones/` | `/opciones/crear/` | `/opciones/<id>/` | `/opciones/<id>/editar/` | `/opciones/<id>/eliminar/` |
| Participaciones | `/participaciones/` | `/participaciones/crear/` | `/participaciones/<id>/` | `/participaciones/<id>/editar/` | `/participaciones/<id>/eliminar/` |
| Respuestas | `/respuestas/` | `/respuestas/crear/` | `/respuestas/<id>/` | `/respuestas/<id>/editar/` | `/respuestas/<id>/eliminar/` |
| Historial | `/historial/` | `/historial/crear/` | `/historial/<id>/` | `/historial/<id>/editar/` | `/historial/<id>/eliminar/` |

- **Acceso:** la única vista pública es la bienvenida (`/`). Todo el CRUD exige iniciar sesión en `/login/` (`LoginRequiredMixin`). El cierre de sesión es `/logout/`.
- **Formularios:** `core/forms.py` define un `ModelForm` por entidad, con campos explícitos y widgets personalizados.
- **Vistas:** `core/views.py` (vistas base reutilizables y una clase por operación y entidad). Las rutas están en `core/urls.py`.
- **Plantillas:** `core/templates/core/crud/` (lista, detalle, formulario y confirmación de eliminación) y `core/templates/registration/login.html`.
- **Estado de la encuesta:** no se edita desde el formulario. Cambia con `cambiar_estado()`, que valida las transiciones y registra el historial.
- **Evidencias:** `Evidencias_Eva3.pdf`.