from django.urls import include, path
from rest_framework import routers

from . import views

router = routers.DefaultRouter()
router.register('encuestas', views.EncuestaViewSet)
router.register('preguntas', views.PreguntaViewSet)
router.register('opciones', views.OpcionViewSet)
router.register('participaciones', views.ParticipacionViewSet)
router.register('respuestas', views.RespuestaViewSet)
router.register('historial', views.HistorialEstadoViewSet)

urlpatterns = [
    # Vista pública de bienvenida
    path('', views.inicio, name='inicio'),

    # CRUD web: Encuesta
    path('encuestas/', views.EncuestaListView.as_view(), name='encuesta_lista'),
    path('encuestas/crear/', views.EncuestaCreateView.as_view(), name='encuesta_crear'),
    path('encuestas/<int:pk>/', views.EncuestaDetailView.as_view(), name='encuesta_detalle'),
    path('encuestas/<int:pk>/editar/', views.EncuestaUpdateView.as_view(), name='encuesta_editar'),
    path('encuestas/<int:pk>/eliminar/', views.EncuestaDeleteView.as_view(), name='encuesta_eliminar'),

    # CRUD web: Pregunta
    path('preguntas/', views.PreguntaListView.as_view(), name='pregunta_lista'),
    path('preguntas/crear/', views.PreguntaCreateView.as_view(), name='pregunta_crear'),
    path('preguntas/<int:pk>/', views.PreguntaDetailView.as_view(), name='pregunta_detalle'),
    path('preguntas/<int:pk>/editar/', views.PreguntaUpdateView.as_view(), name='pregunta_editar'),
    path('preguntas/<int:pk>/eliminar/', views.PreguntaDeleteView.as_view(), name='pregunta_eliminar'),

    # CRUD web: Opcion
    path('opciones/', views.OpcionListView.as_view(), name='opcion_lista'),
    path('opciones/crear/', views.OpcionCreateView.as_view(), name='opcion_crear'),
    path('opciones/<int:pk>/', views.OpcionDetailView.as_view(), name='opcion_detalle'),
    path('opciones/<int:pk>/editar/', views.OpcionUpdateView.as_view(), name='opcion_editar'),
    path('opciones/<int:pk>/eliminar/', views.OpcionDeleteView.as_view(), name='opcion_eliminar'),

    # CRUD web: Participacion
    path('participaciones/', views.ParticipacionListView.as_view(), name='participacion_lista'),
    path('participaciones/crear/', views.ParticipacionCreateView.as_view(), name='participacion_crear'),
    path('participaciones/<int:pk>/', views.ParticipacionDetailView.as_view(), name='participacion_detalle'),
    path('participaciones/<int:pk>/editar/', views.ParticipacionUpdateView.as_view(), name='participacion_editar'),
    path('participaciones/<int:pk>/eliminar/', views.ParticipacionDeleteView.as_view(), name='participacion_eliminar'),

    # CRUD web: Respuesta
    path('respuestas/', views.RespuestaListView.as_view(), name='respuesta_lista'),
    path('respuestas/crear/', views.RespuestaCreateView.as_view(), name='respuesta_crear'),
    path('respuestas/<int:pk>/', views.RespuestaDetailView.as_view(), name='respuesta_detalle'),
    path('respuestas/<int:pk>/editar/', views.RespuestaUpdateView.as_view(), name='respuesta_editar'),
    path('respuestas/<int:pk>/eliminar/', views.RespuestaDeleteView.as_view(), name='respuesta_eliminar'),

    # CRUD web: HistorialEstado
    path('historial/', views.HistorialListView.as_view(), name='historial_lista'),
    path('historial/crear/', views.HistorialCreateView.as_view(), name='historial_crear'),
    path('historial/<int:pk>/', views.HistorialDetailView.as_view(), name='historial_detalle'),
    path('historial/<int:pk>/editar/', views.HistorialUpdateView.as_view(), name='historial_editar'),
    path('historial/<int:pk>/eliminar/', views.HistorialDeleteView.as_view(), name='historial_eliminar'),

    # API REST (sin cambios)
    path('api/', include(router.urls)),
]