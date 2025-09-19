from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "12345"  # required for session

# Dummy user (you can change username and password)
USER = {"username": "admin", "password": "1234"}

@app.route('/')
def login():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']

    if username == USER['username'] and password == USER['password']:
        session['user'] = username
        return redirect(url_for("home"))
    else:
        return "<h3>Invalid username or password</h3><a href='/'>Try Again</a>"

@app.route('/home')
def home():
    if 'user' in session:
        return render_template("home.html", user=session['user'])
    return redirect(url_for("login"))

@app.route('/attendance')
def attendance():
    if 'user' in session:
        return render_template("attendance.html")
    return redirect(url_for("login"))

@app.route('/fees')
def fees():
    if 'user' in session:
        return render_template("fees.html")
    return redirect(url_for("login"))

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
