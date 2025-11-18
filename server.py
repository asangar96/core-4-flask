from flask import Flask, render_template, session, redirect, url_for, request
import random

app=Flask(__name__)
app.secret_key = 'programacionfullstack'

@app.route('/')
def pagina_inicio():
    return render_template('index.html')

@app.route('/enviar', methods=['POST'])
def enviar_datos():
    session['nombre_usuario'] = request.form['nombre_usuario']
    session['lugar_viaje'] = request.form['lugar_viaje']
    session['numero_anios'] = request.form['numero_anios']
    session['comida_favorita'] = request.form['comida_favorita']
    return redirect(url_for('mostrar_futuro'))

@app.route('/futuro')
def mostrar_futuro():
    decision_destino = random.randint(0, 1)
    return render_template('index_futuro.html', destino=decision_destino)

if __name__==("__main__"):
    app.run(debug=True)