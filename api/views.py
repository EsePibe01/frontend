from rest_framework.response import Response
from rest_framework.decorators import api_view
from productos.models import Producto
from .serializador import ProductoSerializers

@api_view(['GET'])
def get_obtener_producto_random(request):
    producto = Producto.objects.order_by('?').first()
    serializer = ProductoSerializers(producto)
    return Response(serializer.data)

@api_view(['GET'])
def get_obtener_todas(request):
    producto = Producto.objects.all()
    serializer = ProductoSerializers(producto, many=True)
    return Response(serializer.data)