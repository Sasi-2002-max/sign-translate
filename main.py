from flask import Flask, render_template, request
from utils.text_processing import preprocess_text
from utils.sign_mapper import map_words_to_signs

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    signs = []
    original_text = ""

    if request.method == "POST":
        original_text = request.form.get("text", "")
        words = preprocess_text(original_text)
        signs = map_words_to_signs(words)

    return render_template(
        "index.html",
        signs=signs,
        original_text=original_text
    )

if __name__ == "__main__":
    app.run(debug=True)



