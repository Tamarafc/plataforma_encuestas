from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.core.exceptions import ValidationError
from django.shortcuts import render
from django.urls import reverse
from django.views.generic import (
    CreateView, DeleteView, DetailView, ListView, UpdateView,
)
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .forms import (
    EncuestaForm, HistorialEstadoForm, OpcionForm,
    ParticipacionForm, PreguntaForm, RespuestaForm,
)
from .models import Encuesta, Pregunta, Opcion, Participacion, Respuesta, HistorialEstado
from .serializers import (
    EncuestaSerializer, PreguntaSerializer, OpcionSerializer,
    ParticipacionSerializer, RespuestaSerializer, HistorialEstadoSerializer,
)


# ---------------------------------------------------------------
# Vistas simples
# ---------------------------------------------------------------
def inicio(request):
    return render(request, 'core/inicio.html')


def pagina_no_encontrada(request, exception):
    return render(request, '404.html', status=404)


# ---------------------------------------------------------------
# CRUD web con vistas basadas en clases (CBV)
# ---------------------------------------------------------------
def valor_campo(objeto, nombre):
    """Devuelve el valor de un campo listo para mostrarse en pantalla."""
    metodo = getattr(objeto, f'get_{nombre}_display', None)
    valor = metodo() if metodo else getattr(objeto, nombre)
    if isinstance(valor, bool):
        return 'Sí' if valor else 'No'
    if valor is None or valor == '':
        return '—'
    return valor


class CrudMixin(LoginRequiredMixin):
    """Lo que comparten las 5 vistas de cada entidad: exige login y pasa datos a la plantilla."""
    prefijo = ''           # ej: 'encuesta' -> encuesta_lista, encuesta_detalle...
    titulo_singular = ''
    titulo_plural = ''
    campos = []            # [(nombre_del_campo, 'Etiqueta'), ...]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['prefijo'] = self.prefijo
        context['titulo_singular'] = self.titulo_singular
        context['titulo_plural'] = self.titulo_plural
        return context

    def get_success_url(self):
        return reverse(f'{self.prefijo}_lista')


class CrudListView(CrudMixin, ListView):
    template_name = 'core/crud/lista.html'
    context_object_name = 'objetos'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['columnas'] = [etiqueta for _, etiqueta in self.campos]
        context['filas'] = [
            {'pk': obj.pk, 'valores': [valor_campo(obj, nombre) for nombre, _ in self.campos]}
            for obj in context['objetos']
        ]
        return context


class CrudDetailView(CrudMixin, DetailView):
    template_name = 'core/crud/detalle.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['datos'] = [
            (etiqueta, valor_campo(self.object, nombre)) for nombre, etiqueta in self.campos
        ]
        return context


class CrudCreateView(CrudMixin, SuccessMessageMixin, CreateView):
    template_name = 'core/crud/formulario.html'
    success_message = 'Registro creado correctamente.'


class CrudUpdateView(CrudMixin, SuccessMessageMixin, UpdateView):
    template_name = 'core/crud/formulario.html'
    success_message = 'Registro modificado correctamente.'


class CrudDeleteView(CrudMixin, SuccessMessageMixin, DeleteView):
    template_name = 'core/crud/confirmar_eliminar.html'
    success_message = 'Registro eliminado correctamente.'


# ----- Encuesta -----
class EncuestaConfig:
    model = Encuesta
    prefijo = 'encuesta'
    titulo_singular = 'Encuesta'
    titulo_plural = 'Encuestas'
    campos = [
        ('titulo', 'Título'), ('estado', 'Estado'), ('es_publica', '¿Es pública?'),
        ('creador', 'Creador'), ('fecha_inicio', 'Inicio'), ('fecha_fin', 'Término'),
    ]


class EncuestaListView(EncuestaConfig, CrudListView):
    pass


class EncuestaDetailView(EncuestaConfig, CrudDetailView):
    pass


class EncuestaCreateView(EncuestaConfig, CrudCreateView):
    form_class = EncuestaForm

    def form_valid(self, form):
        form.instance.creador = self.request.user   # el creador es quien está logueado
        return super().form_valid(form)


class EncuestaUpdateView(EncuestaConfig, CrudUpdateView):
    form_class = EncuestaForm


class EncuestaDeleteView(EncuestaConfig, CrudDeleteView):
    pass


# ----- Pregunta -----
class PreguntaConfig:
    model = Pregunta
    prefijo = 'pregunta'
    titulo_singular = 'Pregunta'
    titulo_plural = 'Preguntas'
    campos = [
        ('encuesta', 'Encuesta'), ('texto', 'Texto'), ('tipo', 'Tipo'),
        ('orden', 'Orden'), ('obligatoria', '¿Obligatoria?'),
    ]


class PreguntaListView(PreguntaConfig, CrudListView):
    pass


class PreguntaDetailView(PreguntaConfig, CrudDetailView):
    pass


class PreguntaCreateView(PreguntaConfig, CrudCreateView):
    form_class = PreguntaForm


class PreguntaUpdateView(PreguntaConfig, CrudUpdateView):
    form_class = PreguntaForm


class PreguntaDeleteView(PreguntaConfig, CrudDeleteView):
    pass


# ----- Opcion -----
class OpcionConfig:
    model = Opcion
    prefijo = 'opcion'
    titulo_singular = 'Opción'
    titulo_plural = 'Opciones'
    campos = [('pregunta', 'Pregunta'), ('texto', 'Texto')]


class OpcionListView(OpcionConfig, CrudListView):
    pass


class OpcionDetailView(OpcionConfig, CrudDetailView):
    pass


class OpcionCreateView(OpcionConfig, CrudCreateView):
    form_class = OpcionForm


class OpcionUpdateView(OpcionConfig, CrudUpdateView):
    form_class = OpcionForm


class OpcionDeleteView(OpcionConfig, CrudDeleteView):
    pass


# ----- Participacion -----
class ParticipacionConfig:
    model = Participacion
    prefijo = 'participacion'
    titulo_singular = 'Participación'
    titulo_plural = 'Participaciones'
    campos = [('encuesta', 'Encuesta'), ('participante', 'Participante'), ('fecha', 'Fecha')]


class ParticipacionListView(ParticipacionConfig, CrudListView):
    pass


class ParticipacionDetailView(ParticipacionConfig, CrudDetailView):
    pass


class ParticipacionCreateView(ParticipacionConfig, CrudCreateView):
    form_class = ParticipacionForm


class ParticipacionUpdateView(ParticipacionConfig, CrudUpdateView):
    form_class = ParticipacionForm


class ParticipacionDeleteView(ParticipacionConfig, CrudDeleteView):
    pass


# ----- Respuesta -----
class RespuestaConfig:
    model = Respuesta
    prefijo = 'respuesta'
    titulo_singular = 'Respuesta'
    titulo_plural = 'Respuestas'
    campos = [
        ('participacion', 'Participación'), ('pregunta', 'Pregunta'),
        ('opcion', 'Opción elegida'), ('texto_respuesta', 'Respuesta de texto'),
    ]


class RespuestaListView(RespuestaConfig, CrudListView):
    pass


class RespuestaDetailView(RespuestaConfig, CrudDetailView):
    pass


class RespuestaCreateView(RespuestaConfig, CrudCreateView):
    form_class = RespuestaForm


class RespuestaUpdateView(RespuestaConfig, CrudUpdateView):
    form_class = RespuestaForm


class RespuestaDeleteView(RespuestaConfig, CrudDeleteView):
    pass


# ----- HistorialEstado -----
class HistorialConfig:
    model = HistorialEstado
    prefijo = 'historial'
    titulo_singular = 'Historial de estado'
    titulo_plural = 'Historial de estados'
    campos = [
        ('encuesta', 'Encuesta'), ('estado_anterior', 'Estado anterior'),
        ('estado_nuevo', 'Estado nuevo'), ('cambiado_por', 'Cambiado por'), ('fecha', 'Fecha'),
    ]


class HistorialListView(HistorialConfig, CrudListView):
    pass


class HistorialDetailView(HistorialConfig, CrudDetailView):
    pass


class HistorialCreateView(HistorialConfig, CrudCreateView):
    form_class = HistorialEstadoForm


class HistorialUpdateView(HistorialConfig, CrudUpdateView):
    form_class = HistorialEstadoForm


class HistorialDeleteView(HistorialConfig, CrudDeleteView):
    pass


# ---------------------------------------------------------------
# API REST (ViewSets)
# ---------------------------------------------------------------
class EncuestaViewSet(viewsets.ModelViewSet):
    queryset = Encuesta.objects.all()
    serializer_class = EncuestaSerializer

    def _cambiar_estado(self, request, nuevo_estado):
        encuesta = self.get_object()
        usuario = request.user if request.user.is_authenticated else None
        try:
            encuesta.cambiar_estado(nuevo_estado, usuario)
        except ValidationError as error:
            return Response({'detail': error.messages}, status=status.HTTP_400_BAD_REQUEST)
        return Response(self.get_serializer(encuesta).data)

    @action(detail=True, methods=['post'])
    def publicar(self, request, pk=None):
        return self._cambiar_estado(request, 'publicada')

    @action(detail=True, methods=['post'])
    def cerrar(self, request, pk=None):
        return self._cambiar_estado(request, 'cerrada')

    @action(detail=True, methods=['get'])
    def resultados(self, request, pk=None):
        encuesta = self.get_object()
        return Response({
            'encuesta': encuesta.titulo,
            'total_participantes': encuesta.total_participantes(),
            'participaciones_ultimos_7_dias': encuesta.participaciones_recientes(),
            'preguntas': encuesta.resultados(),
        })

    @action(detail=False, methods=['get'])
    def mas_activas(self, request):
        return Response(self.get_serializer(Encuesta.mas_activas(), many=True).data)


class PreguntaViewSet(viewsets.ModelViewSet):
    queryset = Pregunta.objects.all().order_by('encuesta', 'orden')
    serializer_class = PreguntaSerializer


class OpcionViewSet(viewsets.ModelViewSet):
    queryset = Opcion.objects.all()
    serializer_class = OpcionSerializer


class ParticipacionViewSet(viewsets.ModelViewSet):
    queryset = Participacion.objects.all()
    serializer_class = ParticipacionSerializer


class RespuestaViewSet(viewsets.ModelViewSet):
    queryset = Respuesta.objects.all()
    serializer_class = RespuestaSerializer


class HistorialEstadoViewSet(viewsets.ModelViewSet):
    queryset = HistorialEstado.objects.all().order_by('-fecha')
    serializer_class = HistorialEstadoSerializer