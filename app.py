from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/show", methods=['POST'])
def show():
    name = None
    if request.method == 'POST':
        name = request.form.get('name', "No Input")
    return render_template('show.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)