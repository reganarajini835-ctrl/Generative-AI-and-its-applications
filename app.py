from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def generate_response(prompt, category):

    if category == "Education":
        return f"""
Education AI Assistant

Topic: {prompt}

Explanation:
Generative AI helps students understand difficult
concepts, prepare notes, create quizzes and improve
their learning experience.
"""

    elif category == "Business":
        return f"""
Business AI Assistant

Topic: {prompt}

Explanation:
Generative AI helps businesses prepare emails,
reports, marketing content and customer messages.
"""

    elif category == "Healthcare":
        return f"""
Healthcare AI Assistant

Topic: {prompt}

Explanation:
Generative AI can help summarize medical information
and support healthcare research. It cannot replace
professional medical advice.
"""

    elif category == "Programming":
        return f"""
Programming AI Assistant

Topic: {prompt}

Explanation:
Generative AI supports developers by explaining
programming concepts, suggesting code and helping
identify errors.
"""

    return "Please select a valid category."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.get_json()

    prompt = data.get("prompt", "").strip()
    category = data.get("category", "Education")

    if not prompt:
        return jsonify({"response": "Please enter your prompt."})

    result = generate_response(prompt, category)

    return jsonify({"response": result})


if __name__ == "__main__":
    app.run(debug=True)