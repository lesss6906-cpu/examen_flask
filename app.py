from flask import Flask, render_template, request
import os

app = Flask(__name__)

preguntas = [
    {"id":1,"tipo":"opcion","pregunta":"¿Qué lenguaje usa Flask?","opciones":["Java","Python","C++","PHP"],"respuesta":"b"},
    {"id":2,"tipo":"opcion","pregunta":"¿Qué significa HTML?","opciones":["Hyper Text Markup Language","High Tech Modern Language","Home Tool Markup Language","Hyperlinks and Text Markup Language"],"respuesta":"a"},
    {"id":3,"tipo":"opcion","pregunta":"Palabra para definir función Python","opciones":["func","def","function","define"],"respuesta":"b"},
    {"id":4,"tipo":"opcion","pregunta":"Archivo de páginas web Flask","opciones":["estilo.css","app.py","index.html","base_datos.sql"],"respuesta":"c"},
    {"id":5,"tipo":"opcion","pregunta":"Carpeta para archivos HTML Flask","opciones":["estaticos","archivos","templates","paginas"],"respuesta":"c"},
    {"id":6,"tipo":"opcion","pregunta":"Método HTTP para enviar formulario","opciones":["GET","POST","SEND","PUT"],"respuesta":"b"},
    {"id":7,"tipo":"opcion","pregunta":"Símbolo para lista Python","opciones":["( )","{ }","[ ]","< >"],"respuesta":"c"},
    {"id":8,"tipo":"opcion","pregunta":"Tipo de dato entero","opciones":["'5'","3.14","10","True"],"respuesta":"c"},
    {"id":9,"tipo":"opcion","pregunta":"Estructura para decisiones","opciones":["for","while","if","def"],"respuesta":"c"},
    {"id":10,"tipo":"opcion","pregunta":"Operador igualdad","opciones":["=","==","===",":="],"respuesta":"b"},
    {"id":11,"tipo":"opcion","pregunta":"Motor de plantillas Flask","opciones":["CSS","Jinja2","JavaScript","PHP"],"respuesta":"b"},
    {"id":12,"tipo":"opcion","pregunta":"Extensión archivos Python","opciones":[".pyt",".py",".python",".pn"],"respuesta":"b"},
    {"id":13,"tipo":"opcion","pregunta":"Ciclo número definido de veces","opciones":["while","if","for","def"],"respuesta":"c"},
    {"id":14,"tipo":"opcion","pregunta":"Función print()","opciones":["Guarda datos","Muestra información en pantalla","Pide datos al usuario","Cierra el programa"],"respuesta":"b"},
    {"id":15,"tipo":"opcion","pregunta":"Framework que usamos","opciones":["Django","Flask","Laravel","React"],"respuesta":"b"},
    {"id":16,"tipo":"vf","pregunta":"Python es lenguaje de programación","respuesta":"Verdadero"},
    {"id":17,"tipo":"vf","pregunta":"Las tuplas se modifican después de crearlas","respuesta":"Falso"},
    {"id":18,"tipo":"vf","pregunta":"Flask es microframework Python","respuesta":"Verdadero"},
    {"id":19,"tipo":"vf","pregunta":"GET muestra datos en la URL","respuesta":"Verdadero"},
    {"id":20,"tipo":"vf","pregunta":"Comentario Python empieza con $","respuesta":"Falso"},
    {"id":21,"tipo":"completar","pregunta":"Importamos la clase ______ con from flask import Flask","respuesta":"Flask"},
    {"id":22,"tipo":"completar","pregunta":"______ template para devolver página HTML","respuesta":"render"},
    {"id":23,"tipo":"completar","pregunta":"Dato True o False es ______","respuesta":"booleano"},
    {"id":24,"tipo":"completar","pregunta":"Decorador @app.route('/______')","respuesta":"/"},
    {"id":25,"tipo":"completar","pregunta":"Bloque reutilizable de código es ______","respuesta":"función"}
]

@app.route('/')
def index():
    return render_template('index.html', preguntas=preguntas)

@app.route('/resultado', methods=['POST'])
def resultado():
    aciertos = 0
    total = len(preguntas)
    for p in preguntas:
        clave = f"p{p['id']}"
        resp_usuario = request.form.get(clave, "").strip()
        if resp_usuario == p['respuesta']:
            aciertos += 1
    calificacion = round((aciertos / total)*10, 2)
    aprobado = aciertos >= 15
    return render_template('resultado.html',aciertos=aciertos,total=total,calificacion=calificacion,aprobado=aprobado)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
