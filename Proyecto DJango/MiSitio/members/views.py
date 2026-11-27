from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.urls import reverse
from django.core.mail import send_mail
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import F
from django.utils import timezone
from .models import Mensaje, Producto, Compra, RegistroSesion
import json
import uuid

def enviar_correo(asunto, mensaje, destino):
    # Si el correo falla, no se cae la página: solo avisa en la terminal
    try:
        send_mail(asunto, mensaje, None, [destino])
    except Exception as error:
        print('No se pudo enviar el correo:', error)

def index(request):
    return render(request, 'index.html')

def perfil(request):
    return render(request, 'perfil.html')

def sesion(request):
    return render(request, 'sesion.html')

def promociones(request):
    return render(request, 'promociones.html')

def pago(request):
    return render(request, 'pago.html')

# FUNCIÓN 1: guardar mensaje de contacto (CREATE)
def contacto(request):
    if request.method == 'POST':
        Mensaje.objects.create(
            nombre=request.POST['nombre'],
            correo=request.POST['correo'],
            telefono=request.POST.get('telefono', ''),
            motivo=request.POST['motivo'],
            mensaje=request.POST['mensaje'],
        )
        return redirect(reverse('contacto') + '?enviado=1')

    enviado = request.GET.get('enviado') == '1'
    return render(request, 'contacto.html', {'enviado': enviado})

# FUNCIÓN 2: listar productos desde la BD (READ)
def productos(request):
    categorias = ['Accesorios Personales', 'Electrónicos', 'Hogar', 'Niños']
    grupos = [(cat, Producto.objects.filter(categoria=cat)) for cat in categorias]
    return render(request, 'productoss.html', {'grupos': grupos})

# FUNCIÓN 3: agregar al carrito, revisando el stock (CREATE)
def agregar_compra(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False}, status=405)

    datos = json.loads(request.body)
    correo = datos['correo']
    por_id = bool(datos.get('producto_id'))

    if por_id:
        prod = Producto.objects.filter(id=datos['producto_id']).first()
    else:
        prod = Producto.objects.filter(nombre=datos['producto']).first()

    if prod:
        en_carrito = Compra.objects.filter(correo=correo, producto_ref=prod, pagada=False).count()
        if prod.stock <= en_carrito:
            return JsonResponse({'ok': False, 'mensaje': f'Ya no hay más stock de {prod.nombre}.'})

    nombre = prod.nombre if (por_id and prod) else datos['producto']
    precio = prod.precio if (por_id and prod) else datos['precio']

    Compra.objects.create(correo=correo, producto=nombre, precio=precio, producto_ref=prod)
    return JsonResponse({'ok': True})

# FUNCIÓN 4: consultar el carrito y las compras de un usuario (READ)
def mis_compras(request):
    correo = request.GET.get('correo', '')
    compras = Compra.objects.filter(correo=correo).order_by('-fecha')
    datos = [{
        'producto': c.producto,
        'precio': c.precio,
        'pagada': c.pagada,
        'folio': c.folio,
        'metodo': c.metodo_pago,
        'fecha': timezone.localtime(c.fecha).strftime('%d/%m/%Y %H:%M'),
    } for c in compras]
    return JsonResponse({'compras': datos})

# FUNCIÓN 5: vaciar el carrito (solo lo que no se ha pagado) (DELETE)
def vaciar_compras(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False}, status=405)
    datos = json.loads(request.body)
    Compra.objects.filter(correo=datos['correo'], pagada=False).delete()
    return JsonResponse({'ok': True})

# FUNCIÓN 6: validar inicio de sesión y registrarlo (READ + CREATE)
def validar_sesion(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False}, status=405)

    datos = json.loads(request.body)
    correo = datos.get('correo', '')
    password = datos.get('password', '')

    usuario = User.objects.filter(email=correo).first()
    valido = None
    if usuario:
        valido = authenticate(request, username=usuario.username, password=password)

    RegistroSesion.objects.create(correo=correo, exitoso=valido is not None)
    return JsonResponse({'ok': valido is not None})

# FUNCIÓN 7: registrar usuario nuevo y mandar correo de bienvenida (CREATE)
def registro(request):
    error = ''
    exito = False

    if request.method == 'POST':
        correo = request.POST.get('correo', '').strip()
        password = request.POST.get('password', '')
        confirmar = request.POST.get('confirmar', '')

        if User.objects.filter(email=correo).exists():
            error = 'Ya existe una cuenta con ese correo.'
        elif len(password) < 4:
            error = 'La contraseña debe tener al menos 4 caracteres.'
        elif password != confirmar:
            error = 'Las contraseñas no coinciden.'
        else:
            User.objects.create_user(username=correo, email=correo, password=password)
            exito = True
            enviar_correo(
                '¡Bienvenido(a) a Comercio Albino!',
                'Hola,\n\n'
                'Tu registro en Comercio Albino fue exitoso. '
                'Ya puedes iniciar sesión con este correo y comprar tus productos.\n\n'
                '¡Gracias por registrarte!\n'
                'Comercio Albino\n'
                'Ciudad Mante, Tamaulipas',
                correo,
            )

    return render(request, 'registro.html', {'error': error, 'exito': exito})

# FUNCIÓN 8: pagar con tarjeta (simulado), descontar stock y mandar correo (UPDATE)
def procesar_pago(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False}, status=405)

    datos = json.loads(request.body)
    correo = datos['correo']
    ultimos4 = str(datos['ultimos4'])[-4:]  # nunca se recibe ni se guarda el número completo

    items = list(Compra.objects.filter(correo=correo, pagada=False))
    if not items:
        return JsonResponse({'ok': False, 'mensaje': 'Tu carrito está vacío.'})

    cantidades = {}
    for item in items:
        if item.producto_ref_id:
            cantidades[item.producto_ref_id] = cantidades.get(item.producto_ref_id, 0) + 1

    with transaction.atomic():
        for pid, cant in cantidades.items():
            prod = Producto.objects.get(id=pid)
            if prod.stock < cant:
                return JsonResponse({
                    'ok': False,
                    'mensaje': f'Solo quedan {prod.stock} de {prod.nombre}. Vacía tu carrito y vuelve a elegir.'
                })

        for pid, cant in cantidades.items():
            Producto.objects.filter(id=pid).update(stock=F('stock') - cant)

        folio = 'CA-' + uuid.uuid4().hex[:8].upper()
        metodo = f'Tarjeta terminación {ultimos4}'
        Compra.objects.filter(id__in=[i.id for i in items]).update(
            pagada=True, folio=folio, metodo_pago=metodo
        )

    total = sum(i.precio for i in items)
    fecha = timezone.localtime().strftime('%d/%m/%Y %H:%M')

    detalle = '\n'.join(f'- {i.producto}: ${i.precio}' for i in items)
    enviar_correo(
        f'Tu compra en Comercio Albino ({folio})',
        'Hola,\n\n'
        '¡Gracias por tu compra! Este es el resumen de tu pedido:\n\n'
        f'Folio: {folio}\n'
        f'Fecha: {fecha}\n'
        f'Método de pago: {metodo}\n\n'
        f'{detalle}\n\n'
        f'Total pagado: ${total}\n\n'
        'Comercio Albino\n'
        'Ciudad Mante, Tamaulipas',
        correo,
    )

    return JsonResponse({
        'ok': True,
        'folio': folio,
        'fecha': fecha,
        'metodo': metodo,
        'total': total,
        'productos': [{'producto': i.producto, 'precio': i.precio} for i in items],
    })

def pago(request):
    return render(request, 'pago.html')