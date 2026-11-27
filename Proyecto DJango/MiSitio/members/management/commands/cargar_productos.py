from django.core.management.base import BaseCommand
from members.models import Producto

PRODUCTOS = [
    # Accesorios Personales
    ("Gorras", "Estilos modernos para uso diario.", 120, "imagenes/gorras.webp", "Accesorios Personales"),
    ("Sombreros Protectores", "Protección contra el sol y gran comodidad.", 90, "imagenes/sombreros.webp", "Accesorios Personales"),
    ("Guantes", "Ideales para motociclistas para proteger del sol", 150, "imagenes/invierno.png", "Accesorios Personales"),
    ("Buff", "Accesorio versátil para proteger cuello y rostro.", 100, "imagenes/buff.jpg", "Accesorios Personales"),
    ("Capuchas", "Protección extra contra frío y viento.", 100, "imagenes/capuchas.webp", "Accesorios Personales"),
    ("Carteras", "Prácticas para guardar dinero y tarjetas.", 100, "imagenes/carteras.jpg", "Accesorios Personales"),
    ("Monederos", "Compactos y útiles para monedas.", 50, "imagenes/monederos.webp", "Accesorios Personales"),
    ("Ligas", "Accesorios sencillos para el cabello.", 20, "imagenes/ligas.webp", "Accesorios Personales"),
    ("Mangas", "Accesorios para cubrir del calor.", 40, "imagenes/mangas.jpg", "Accesorios Personales"),
    ("Cepillos", "Flexibles para eliminar nudos.", 60, "imagenes/cepillo.webp", "Accesorios Personales"),

    # Electrónicos
    ("Fundas para celular", "Protección para diferentes modelos de celular.", 160, "imagenes/fundauniversal.jpg", "Electrónicos"),
    ("Pilas", "Energía para controles y aparatos electrónicos.", 50, "imagenes/pilas.webp", "Electrónicos"),
    ("Controles universales", "Compatibles con la mayoría de televisores.", 120, "imagenes/control.jpg", "Electrónicos"),
    ("Extensión Eléctrica", "Conecta varios aparatos fácilmente.", 150, "imagenes/extension.jpg", "Electrónicos"),
    ("Cargadores", "Para cargar celulares y dispositivos.", 100, "imagenes/cargador.jpg", "Electrónicos"),
    ("Audífonos Bluetooth", "Escucha música sin cables.", 150, "imagenes/audiblu.webp", "Electrónicos"),
    ("Audífonos de cable", "Sonido claro para celulares y computadoras.", 50, "imagenes/audicab.jpg", "Electrónicos"),
    ("Cables RCA", "Conexión de audio y video para equipos electrónicos.", 50, "imagenes/rca.jpg", "Electrónicos"),
    ("Lámparas Minera", "Iluminación portátil para emergencias.", 200, "imagenes/lamparas.png", "Electrónicos"),
    ("Linterna recargable", "Iluminación portátil para emergencias.", 150, "imagenes/linterna.jpg", "Electrónicos"),

    # Hogar
    ("Pinzas", "Herramienta útil para el hogar.", 70, "imagenes/pinzas.webp", "Hogar"),
    ("Resistencias", "Ideales para calentar agua rápidamente.", 50, "imagenes/resistencia.webp", "Hogar"),
    ("Cuadritela", "Útil para limpieza y diferentes tareas del hogar.", 20, "imagenes/cuadri.jpg", "Hogar"),
    ("Encendedores", "Prácticos para uso diario.", 10, "imagenes/encende.jpg", "Hogar"),
    ("Encendedores Recargables", "Prácticos para uso diario.", 40, "imagenes/encendedor.webp", "Hogar"),
    ("Antenas", "Mejora la señal de televisión.", 70, "imagenes/antenas.webp", "Hogar"),
    ("Rastrillos", "Para cuidado personal.", 35, "imagenes/rastrillos.webp", "Hogar"),
    ("Pinzas para ceja", "Accesorio básico de belleza.", 20, "imagenes/depilar.webp", "Hogar"),
    ("Cortauñas", "Herramienta práctica para higiene personal.", 30, "imagenes/corta.webp", "Hogar"),
    ("Pomadas", "Alivio para molestias musculares leves.", 50, "imagenes/pomada.webp", "Hogar"),
    ("Esponja Fibra", "Ideal para limpieza del hogar.", 20, "imagenes/esponja.jpg", "Hogar"),
    ("Lotería", "Juego tradicional para toda la familia.", 50, "imagenes/loteria.jpg", "Hogar"),
    ("Baraja Española", "Cartas clásicas para juegos.", 50, "imagenes/baraja.webp", "Hogar"),
    ("Mini Espejos", "Perfectos para usar en cualquier sitio.", 20, "imagenes/espejo.webp", "Hogar"),
    ("Cepillo antipiojos", "Ideal y efectivo para deshacerse de piojos.", 50, "imagenes/piojo.webp", "Hogar"),

    # Niños
    ("Carros", "Juguetes divertidos para los pequeños.", 250, "imagenes/carros.jpg", "Niños"),
    ("Motos", "Juguetes para horas de entretenimiento.", 250, "imagenes/motos.webp", "Niños"),
    ("Pistolas de juguete", "Diversión para juegos infantiles.", 120, "imagenes/pistola.webp", "Niños"),
    ("Sombreros Protectores", "Protección para niños en días soleados.", 90, "imagenes/somni.webp", "Niños"),
    ("Canicas", "Diversión para los niños.", 50, "imagenes/canicas.jpg", "Niños"),
]

class Command(BaseCommand):
    help = "Carga los productos de Comercio Albino en la base de datos"

    def handle(self, *args, **options):
        for nombre, desc, precio, imagen, categoria in PRODUCTOS:
            Producto.objects.update_or_create(
                nombre=nombre,
                categoria=categoria,
                defaults={"descripcion": desc, "precio": precio, "imagen": imagen},
            )
        self.stdout.write(self.style.SUCCESS(f"{len(PRODUCTOS)} productos cargados"))