
# Importar
from flask import Flask, render_template, request

app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variables que permiten calcular el consumo energético
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5
    return size * home_coef + lights * light_coef + device * devices_coef


# La primera página
@app.route('/')
def index():
    return render_template('index.html')


# Segunda página
@app.route('/<size>')
def lights(size):
    return render_template('lights.html', size=size)


# La tercera página
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
        'electronics.html',
        size=size,
        lights=lights
    )


# Cálculo
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template(
        'end.html',
        result=result_calculate(
            int(size),
            int(lights),
            int(device)
        )
    )


# El formulario
@app.route('/form')
def form():
    return render_template('form.html')


# Resultados del formulario
@app.route('/submit', methods=['POST'])
def submit_form():

    # Recoger los datos del formulario
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']
    number = request.form['number']

    # Guardar los datos en form.txt
    with open('form.txt', 'a', encoding='utf-8') as f:
        f.write(name + '\n')
        f.write(email + '\n')
        f.write(address + '\n')
        f.write(date + '\n')
        f.write(number + '\n')
        f.write('--------------------\n')

    # Mostrar los resultados
    return render_template(
        'form_result.html',
        name=name,
        email=email,
        address=address,
        date=date,
        number=number
    )


app.run(debug=True)
