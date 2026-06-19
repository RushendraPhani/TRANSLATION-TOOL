from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data["text"]
    target = data["target"]

    url = "https://api.mymemory.translated.net/get"
    params = {
        "q": text,
        "langpair": f"en|{target}"
    }

    response = requests.get(url, params=params)
    result = response.json()
    translated = result["responseData"]["translatedText"]
    return jsonify({"translated": translated})

if __name__ == "__main__":
    app.run(debug=True)
    