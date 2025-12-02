from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "ZipGo service online for CIE set 183"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=12184)


