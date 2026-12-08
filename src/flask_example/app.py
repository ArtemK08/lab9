from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Тимчасове сховище в пам'яті
credentials = []
cred_id_counter = 0


@app.route('/')
def index():
    return render_template('index.html', credentials=credentials)


@app.route('/add', methods=['POST'])
def add():
    global cred_id_counter
    service = request.form.get('service', '').strip()
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '').strip()

    if service and username and password:
        cred_id_counter += 1
        credentials.append({
            'id': cred_id_counter,
            'service': service,
            'username': username,
            'password': password,
            'visible': False
        })

    return redirect(url_for('index'))


@app.route('/toggle/<int:id>')
def toggle(id):
    for item in credentials:
        if item['id'] == id:
            item['visible'] = not item['visible']
            break
    return redirect(url_for('index'))


@app.route('/delete/<int:id>')
def delete(id):
    global credentials
    credentials = [item for item in credentials if item['id'] != id]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
