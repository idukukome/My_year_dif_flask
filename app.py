from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def date_diff():
    result = None
    if request.method == 'POST':
        start_date = request.form['start']
        end_date = request.form['end']
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            end = datetime.strptime(end_date, '%Y-%m-%d')
            result = abs((end - start).days)
        except ValueError:
            result = "Invalid date format"
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
    