from flask import Flask, request, jsonify, send_file
from transformers import pipeline

app = Flask(__name__)
summarizer = pipeline("text-generation", model="gpt2")
generator = pipeline(
    "text-generation",
    model="gpt2"
)
@app.route("/")
def home():
    return send_file("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.json
    text = data["text"]

    result = generator(text, max_length=60, num_return_sequences=1)

    return jsonify({
        "generated_text": result[0]["generated_text"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

