from django.shortcuts import render, redirect

from .models import Cliente

from django.http import StreamingHttpResponse
from .interprete import generate_frames


# Create your views here.
def index(request):
    return render(request, 'index.html')

""" VISTAS PARA CLIENTES Y USUARIOS """
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate

from .forms import ClienteForm

def login_view(request):
    return render(request, 'login.html')

def crear_cuenta_view(request):
    return render(request, 'createAnAccount.html')

def loginUsuario(request):
    context = {}
    if request.method == 'POST':
        dataUsuario = request.POST['usuario']
        dataPassword = request.POST['password']

        usuarioAuth = authenticate(request, username=dataUsuario, password=dataPassword)
        if usuarioAuth is not None:
            login(request, usuarioAuth)
            return redirect('/cuenta')
        else:
            context = {'mensajeError': 'Datos incorrectos'}

    return render(request, 'login.html', context)

def crearUsuario(request):
    if request.method == 'POST':
        dataUsuario = request.POST['nuevoUsuario']
        dataPassword = request.POST['nuevoPassword']

        if User.objects.filter(username=dataUsuario).exists():
            return render(request, 'createAnAccount.html', {'mensajeError': 'El usuario ya existe'})

        nuevoUsuario = User.objects.create_user(username=dataUsuario, password=dataPassword)
        if nuevoUsuario is not None:
            login(request, nuevoUsuario)
            return redirect('/cuenta')

    return render(request, 'createAnAccount.html')

def logoutUsuario(request):
    logout(request)
    return redirect('/login')

def cuentaUsuario(request):
    usuario = request.user
    try:
        cliente = Cliente.objects.get(usuario=usuario)
        frmCliente = ClienteForm(
            instance=cliente,
            initial={
                'nombre': usuario.first_name,
                'apellidos': usuario.last_name
            }
        )
    except Cliente.DoesNotExist:
        frmCliente = ClienteForm(
            initial={
                'nombre': usuario.first_name,
                'apellidos': usuario.last_name
            }
        )

    context = {
        'frmCliente': frmCliente,
        'nombre': usuario.first_name,
        'apellidos': usuario.last_name
    }
    return render(request, 'cuenta.html', context)

def actualizarCliente(request):
    mensaje = ""
    user = request.user
    cliente, created = Cliente.objects.get_or_create(usuario=user)

    if request.method == "POST":
        # Usar instance=cliente permite que el formulario actualice directamente ese registro
        frmCliente = ClienteForm(request.POST, instance=cliente)
        if frmCliente.is_valid():
            data = frmCliente.cleaned_data

            # Actualizar datos de User
            user.first_name = data.get('nombre', user.first_name)
            user.last_name = data.get('apellidos', user.last_name)
            user.save()

            # Guardar cambios en Cliente
            frmCliente.save()

            mensaje = "Datos Actualizados"
    else:
        # GET: cargar formulario con los datos actuales
        frmCliente = ClienteForm(
            instance=cliente,
            initial={
                'nombre': user.first_name,
                'apellidos': user.last_name
            }
        )

    context = {
        'frmCliente': frmCliente,
        'mensaje': mensaje,
        'nombre': user.first_name,
        'apellidos': user.last_name
    }

    return render(request, 'cuenta.html', context)

def nosotros(request):
    return render(request, 'nosotros.html')

def contactanos(request):
    return render(request, 'contactanos.html')

def terminosServicio(request):
    return render(request, 'includes/informacion/TerminosDeServicio.html')

def politicaPrivacidad(request):
    return render(request, 'includes/informacion/PoliticaDePrivacidad.html')

def avisoLegal(request):
    return render(request, 'includes/informacion/AvisoLegal.html')

def preguntasFrecuentes(request):
    return render(request, 'includes/informacion/PreguntasFrecuentesFAQ.html')

def contacto(request):
    return render(request, 'includes/informacion/Contacto.html')

def soporteTecnico(request):
    return render(request, 'includes/informacion/SoporteTecnico.html')

def metodosDePago(request):
    return render(request, 'includes/recursosUtiles/MetodosDePago.html')

def garantiaProductoServicio(request):
    return render(request, 'includes/recursosUtiles/GarantiaDeProductoServicio.html')

def seguridadDelSitio(request):
    return render(request, 'includes/recursosUtiles/SeguridadDelSitio.html')

def centroDeAyuda(request):
    return render(request, 'includes/AyudaYsoporte/CentroDeAyuda.html')

def estadoDelServicio(request):
    return render(request, 'includes/AyudaYsoporte/EstadoDelServicio.html')

def guiasDeUso(request):
    return render(request, 'includes/AyudaYsoporte/GuiasDeUso.html')

def recomendacionesNuevosUsuarios(request):
    return render(request, 'includes/AyudaYsoporte/RecomendacionesNuevosUsuarios.html')

def interprete_vista(request):
    return render(request, 'interprete.html')

def video_feed(request):
    return StreamingHttpResponse(generate_frames(),
                                 content_type='multipart/x-mixed-replace; boundary=frame')