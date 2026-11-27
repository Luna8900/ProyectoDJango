from django.contrib import admin
from .models import Mensaje, Producto, Compra, RegistroSesion

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock')
    list_editable = ('stock',)
    list_filter = ('categoria',)

class CompraAdmin(admin.ModelAdmin):
    list_display = ('correo', 'producto', 'precio', 'pagada', 'folio', 'fecha')
    list_filter = ('pagada',)
    ordering = ('-fecha',)

class RegistroSesionAdmin(admin.ModelAdmin):
    list_display = ('correo', 'exitoso', 'fecha')
    list_filter = ('exitoso',)
    ordering = ('-fecha',)

admin.site.register(Mensaje)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Compra, CompraAdmin)
admin.site.register(RegistroSesion, RegistroSesionAdmin)
