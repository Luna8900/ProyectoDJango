from django.db import models

class Mensaje(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True)
    motivo = models.CharField(max_length=50)
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.motivo}"

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)
    precio = models.IntegerField()
    imagen = models.CharField(max_length=100)  # ej: 'imagenes/gorras.webp'
    categoria = models.CharField(max_length=50)
    stock = models.PositiveIntegerField(default=20)

    def __str__(self):
        return self.nombre

class Compra(models.Model):
    correo = models.EmailField()
    producto = models.CharField(max_length=100)
    precio = models.IntegerField()
    fecha = models.DateTimeField(auto_now_add=True)
    producto_ref = models.ForeignKey(Producto, null=True, blank=True, on_delete=models.SET_NULL)
    pagada = models.BooleanField(default=False)
    folio = models.CharField(max_length=20, blank=True, default='')
    metodo_pago = models.CharField(max_length=50, blank=True, default='')

    def __str__(self):
        return f"{self.correo} - {self.producto}"

class RegistroSesion(models.Model):
    correo = models.EmailField()
    exitoso = models.BooleanField(default=False)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        estado = "exitoso" if self.exitoso else "fallido"
        return f"{self.correo} - {estado} - {self.fecha:%d/%m/%Y %H:%M}"
