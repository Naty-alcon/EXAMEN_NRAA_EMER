from flask import Flask, jsonify,request
app = Flask(__name__)
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route("/")
def index():
    return "Bienvenido al sistema de productos."

@app.route('/acerca')
def acerca():
    info = {
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "NATALY ALCON"
    }
    return jsonify(info)



# GET - Obtener todos los productos
@app.route('/productos', methods=['GET'])
def list_productos():
    return jsonify(productos)

# GET - Obtener un producto específico por ID
@app.route('/productos/<int:producto_id>', methods=['GET'])
def obtener_producto(producto_id):
    producto = None
    for p in productos:
        if p['id'] == producto_id:
            producto = p
            break
    if producto:
        return jsonify(producto)
    return jsonify({'error': 'Producto no encontrado'}), 404

# POST - Crear un nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    nuevo_producto = {
        'id': len(productos)+1,
        'nombre': request.json.get('nombre', ''),
    'precio': request.json.get('precio', 0)
    }
    return jsonify({
        "mensaje": "Producto agregado correctamente",
      
    }), 201

# DELETE - Eliminar un producto por ID
@app.route('/productos/<int:producto_id>', methods=['DELETE'])
def eliminar_producto(producto_id):
    global productos
    producto = None
    for p in productos:
        if p['id'] == producto_id:
            producto = p
            break
    if producto:
        productos = [p for p in productos if p['id'] != producto_id]
        return jsonify({'mensaje': 'Producto eliminado'}), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

if __name__ == "__main__":
    app.run(debug=True)
