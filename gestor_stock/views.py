from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import Producto
from .forms import ProductoForm
from django.db.models.functions import Lower

# Create your views here.


# def home(request):
#     return render(request, 'base.html')


def lista_productos(request):
    busqueda = request.GET.get('buscar', '')
    
    if busqueda:
        productos = (
            Producto.objects.filter(nombre__icontains=busqueda) | 
            Producto.objects.filter(codigo__icontains=busqueda)
        ).order_by(Lower('nombre'))
    else:
        productos = Producto.objects.all().order_by(Lower('nombre'))
    
    return render(request, 'lista_productos.html', {
        'productos': productos,
        'busqueda': busqueda
    })
    

# def agregar_producto(request):
#     return render(request, 'agregar_producto.html')

def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado exitosamente!')
            # return redirect('gestor_stock:lista_productos')  # Redirige a la lista
        else:
            messages.error(request, 'Por favor corrija los errores en el formulario.')
    else:
        form = ProductoForm()
    
    return render(request, 'agregar_producto.html', {'form': form})