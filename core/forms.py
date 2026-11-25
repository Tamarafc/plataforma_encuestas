from django import forms

from .models import (
    Encuesta,
    HistorialEstado,
    Opcion,
    Participacion,
    Pregunta,
    Respuesta,
)

FORMATO_FECHA_HORA = '%Y-%m-%dT%H:%M'


class EncuestaForm(forms.ModelForm):
    class Meta:
        model = Encuesta
        fields = ['titulo', 'descripcion', 'es_publica', 'fecha_inicio', 'fecha_fin']
        labels = {
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'es_publica': '¿Es pública?',
            'fecha_inicio': 'Fecha de inicio',
            'fecha_fin': 'Fecha de término',
        }
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Satisfacción de clientes 2026',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe el objetivo de la encuesta',
            }),
            'es_publica': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'fecha_inicio': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format=FORMATO_FECHA_HORA,
            ),
            'fecha_fin': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format=FORMATO_FECHA_HORA,
            ),
        }


class PreguntaForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['encuesta', 'texto', 'tipo', 'orden', 'obligatoria']
        labels = {
            'encuesta': 'Encuesta',
            'texto': 'Texto de la pregunta',
            'tipo': 'Tipo de pregunta',
            'orden': 'Orden',
            'obligatoria': '¿Es obligatoria?',
        }
        widgets = {
            'encuesta': forms.Select(attrs={'class': 'form-control'}),
            'texto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: ¿Cómo calificas la atención?',
            }),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': '1',
            }),
            'obligatoria': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OpcionForm(forms.ModelForm):
    class Meta:
        model = Opcion
        fields = ['pregunta', 'texto']
        labels = {
            'pregunta': 'Pregunta',
            'texto': 'Texto de la opción',
        }
        widgets = {
            'pregunta': forms.Select(attrs={'class': 'form-control'}),
            'texto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Muy buena',
            }),
        }


class ParticipacionForm(forms.ModelForm):
    class Meta:
        model = Participacion
        fields = ['encuesta', 'participante', 'fecha']
        labels = {
            'encuesta': 'Encuesta',
            'participante': 'Participante',
            'fecha': 'Fecha de participación',
        }
        widgets = {
            'encuesta': forms.Select(attrs={'class': 'form-control'}),
            'participante': forms.Select(attrs={'class': 'form-control'}),
            'fecha': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format=FORMATO_FECHA_HORA,
            ),
        }


class RespuestaForm(forms.ModelForm):
    class Meta:
        model = Respuesta
        fields = ['participacion', 'pregunta', 'opcion', 'texto_respuesta']
        labels = {
            'participacion': 'Participación',
            'pregunta': 'Pregunta',
            'opcion': 'Opción elegida',
            'texto_respuesta': 'Respuesta de texto',
        }
        widgets = {
            'participacion': forms.Select(attrs={'class': 'form-control'}),
            'pregunta': forms.Select(attrs={'class': 'form-control'}),
            'opcion': forms.Select(attrs={'class': 'form-control'}),
            'texto_respuesta': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Solo para preguntas de texto libre',
            }),
        }


class HistorialEstadoForm(forms.ModelForm):
    class Meta:
        model = HistorialEstado
        fields = ['encuesta', 'estado_anterior', 'estado_nuevo', 'cambiado_por', 'fecha']
        labels = {
            'encuesta': 'Encuesta',
            'estado_anterior': 'Estado anterior',
            'estado_nuevo': 'Estado nuevo',
            'cambiado_por': 'Cambiado por',
            'fecha': 'Fecha del cambio',
        }
        widgets = {
            'encuesta': forms.Select(attrs={'class': 'form-control'}),
            'estado_anterior': forms.Select(
                choices=Encuesta.ESTADOS,
                attrs={'class': 'form-control'},
            ),
            'estado_nuevo': forms.Select(
                choices=Encuesta.ESTADOS,
                attrs={'class': 'form-control'},
            ),
            'cambiado_por': forms.Select(attrs={'class': 'form-control'}),
            'fecha': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format=FORMATO_FECHA_HORA,
            ),
        }