from flask import Flask, render_template, request

app = Flask(__name__)

# Ruta para el Menú Principal
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para el Ejercicio 1 (Notas)
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Recogemos los datos del formulario [cite: 29]
        n1 = float(request.form['nota1'])
        n2 = float(request.form['nota2'])
        n3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
        
        promedio = (n1 + n2 + n3) / 3
        
        # Lógica de aprobación [cite: 35]
        estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"
        
        return render_template('ejercicio1.html', promedio=promedio, estado=estado)
    return render_template('ejercicio1.html')

# Ruta para el Ejercicio 2 (Nombres)
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombres = [request.form['nombre1'], request.form['nombre2'], request.form['nombre3']]
        
        # Lógica para encontrar el nombre más largo [cite: 38]
        mas_largo = max(nombres, key=len)
        cantidad = len(mas_largo)
        
        return render_template('ejercicio2.html', nombre=mas_largo, cantidad=cantidad)
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)