from flask import Flask, render_template, request
import pickle
import os

# Load model and vectorizer
model_path = os.path.join("model", "phishing_model.pkl")
vectorizer_path = os.path.join("model", "tfidf_vectorizer.pkl")

with open(model_path, "rb") as model_file:
    model = pickle.load(model_file)

with open(vectorizer_path, "rb") as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)

# Flask app setup
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        email_text = request.form["email_text"]
        email_vector = vectorizer.transform([email_text])
        prediction = model.predict(email_vector)[0]
        result = "🚨 Phishing Email Detected!" if prediction == 1 else "✅ Legitimate Email"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
