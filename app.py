from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    percentage = None
    if request.method == 'POST':
        attended = int(request.form['attended'])
        total = int(request.form['total'])
        if total > 0:
            percentage = round((attended / total) * 100, 2)
    return render_template('index.html', percentage=percentage)

if __name__ == '__main__':
    app.run(debug=True)
