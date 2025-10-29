from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.db.models.functions import Lower

class Producto(models.Model):
    codigo = models.CharField(max_length=50, unique=True, db_index=True)
    nombre = models.CharField(max_length=128)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.00'))])
    stock = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = [Lower('nombre')]
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        indexes = [
            models.Index(fields=['codigo']),
            models.Index(fields=['nombre'])
        ]
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"