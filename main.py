from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def index():
    name = 'Franek'
    lista = ['jabłko', 'banan', 'gruszka']
    return f'''
        <h1>Hello, {name}!</h1>
        <a href="/facts">Fun facts</a>
        <ul>
            <li>{lista[0]}</li>
            <li>{lista[1]}</li>
            <li>{lista[2]}</li>
        </ul>
    '''

@app.route('/facts')
def factc():
    lista = [
        'Większość osób cierpiących na uzależnienie technologiczne doświadcza silnego stresu, gdy znajdują się poza zasięgiem sieci lub nie mogą korzystać ze swoich urządzeń.',
        'Według badania przeprowadzonego w 2018 roku ponad 50% osób w wieku od 18 do 34 lat uważa się za zależne od swoich smartfonów.',
        'Badanie zależności technologicznych jest jednym z najważniejszych obszarów współczesnych badań naukowych.',

    ]
    return f'''
            <a href="/"> Back </a>
            <h1>Fun facts</h1>
            <b>{random.choice(lista)}</b>
            '''
@app.route("/secret")
def rzutmoneta():
    return f'''
            <a href="/"> Back </a>
            <h1>rzut monetą</h1>
            {random.choice(["orzeł", "reszka"])}
            '''
app.run(debug=True)

