from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth import authenticate
from productos.models import Producto
from .serializador import ProductoSerializers

@api_view(['POST'])
def get_login_manual(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    
    if user is not None:
        data = {"access": "token_falso_permitido"} # Lo que espera tu app.js
        response = Response(data)
    else:
        response = Response({"error": "Credenciales incorrectas"}, status=401)
    
    # --- ESTA LINEA ARREGLA EL "FAILED TO FETCH" ---
    response["Access-Control-Allow-Origin"] = "*" 
    return response

# 2. PERSONA RANDOM
@api_view(['GET'])
def get_obtener_producto_random(request):
    producto = Producto.objects.order_by('?').first()
    serializer = ProductoSerializers(producto)
    
    response = Response(serializer.data)
    # --- PERMISO DE ACCESO ---
    response["Access-Control-Allow-Origin"] = "*"
    return response

# 3. TODAS LAS PERSONAS
@api_view(['GET'])
def get_obtener_todas(request):
    productos = Producto.objects.all()
    serializer = ProductoSerializers(productos, many=True)
    
    response = Response(serializer.data)
    # --- PERMISO DE ACCESO ---
    response["Access-Control-Allow-Origin"] = "*"
    return response
