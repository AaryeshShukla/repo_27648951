from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template_string('<h1>Hello</h1>')

if __name__ == '__main__':
    app.run()
