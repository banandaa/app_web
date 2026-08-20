#importa biblioteca
from flask import Flask, render_template, url_for, redirect

#dar apelido para a aplicação (app)
app = Flask(__name__)
@app.route('/')
def hello_world():
    return redirect('/index')

@app.route('/index')
def home():
    return render_template('index.html')

@app.route('/rosa')
def rosa():
    return render_template('rosa.html')
#executar a aplicação

if __name__ == '__main__':
    app.run(debug=True)