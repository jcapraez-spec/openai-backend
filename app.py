from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key="TU_API_KEY_AQUI")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json

    if data["type"] == "text":
        prompt = data["input"]

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        return jsonify({
            "response": response.choices[0].message.content
        })

    return jsonify({"error": "invalid type"})

if __name__ == "__main__":
    app.run()