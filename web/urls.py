from django.urls import path

from . import views

app_name = 'web'

urlpatterns = [
    path('', views.index, name='index'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('contactanos/', views.contactanos, name='contactanos'),

    # 🟣 Vistas para mostrar formularios
    path('login/', views.login_view, name='login'),
    path('crear-cuenta/', views.crear_cuenta_view, name='crearCuenta'),

    # 🟢 Funciones que procesan formularios
    path('loginUsuario/', views.loginUsuario, name='loginUsuario'),
    path('crearUsuario/', views.crearUsuario, name='crearUsuario'),

    path('cuenta/', views.cuentaUsuario, name='cuentaUsuario'),
    path('actualizarCliente/', views.actualizarCliente, name='actualizarCliente'),
    path('logout/', views.logoutUsuario, name='logoutUsuario'),

    # 🔹 otras rutas informativas
    path('terminos-servicio/', views.terminosServicio, name='terminosServicio'),
    path('politica-privacidad/', views.politicaPrivacidad, name='politicaPrivacidad'),
    path('aviso-legal/', views.avisoLegal, name='avisoLegal'),
    path('preguntas-frecuentes/', views.preguntasFrecuentes, name='preguntasFrecuentes'),
    path('contacto/', views.contacto, name='contacto'),
    path('soporte-tecnico/', views.soporteTecnico, name='soporteTecnico'),
    path('metodos-de-pago/', views.metodosDePago, name='metodosDePago'),
    path('garantia-producto-servicio/', views.garantiaProductoServicio, name='garantiaProductoServicio'),
    path('seguridad-del-sitio/', views.seguridadDelSitio, name='seguridadDelSitio'),
    path('ayuda/centro-de-ayuda/', views.centroDeAyuda, name='centroDeAyuda'),
    path('ayuda/estado-del-servicio/', views.estadoDelServicio, name='estadoDelServicio'),
    path('ayuda/guias-de-uso/', views.guiasDeUso, name='guiasDeUso'),
    path('ayuda/recomendaciones-nuevos-usuarios/', views.recomendacionesNuevosUsuarios, name='recomendacionesNuevosUsuarios'),
    path('interprete/', views.interprete_vista, name='interprete_vista'),
    path('interprete/video_feed/', views.video_feed, name='video_feed'),
]
