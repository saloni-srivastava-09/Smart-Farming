import os
from flask import Flask, render_template, request

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/crop", methods=["GET", "POST"])
def crop():

    recommendation = None

    if request.method == "POST":

        soil = request.form["soil"]
        season = request.form["season"]
        water = request.form["water"]

        if season == "Kharif" and water == "High":
            recommendation = "🌾 Rice (Paddy)"

        elif season == "Rabi" and water in ["Medium", "High"]:
            recommendation = "🌾 Wheat"

        elif season == "Zaid" and water == "High":
            recommendation = "🥒 Cucumber"

        elif soil == "Black Soil":
            recommendation = "🌱 Cotton"

        elif soil == "Sandy":
            recommendation = "🥜 Groundnut"

        else:
            recommendation = "🌽 Maize"

    return render_template(
        "crop.html",
        recommendation=recommendation
    )


@app.route("/assistant", methods=["GET", "POST"])
def assistant():

    answer = None

    if request.method == "POST":

        question = request.form["question"].lower()

        if "fertilizer" in question:
            answer = "🌱 Use fertilizer according to your soil and crop requirements."

        elif "water" in question or "irrigation" in question:
            answer = "💧 Give your crop the required amount of water and avoid over-irrigation."

        elif "disease" in question:
            answer = "📷 Upload a clear crop image to identify possible diseases."

        elif "wheat" in question:
            answer = "🌾 Wheat is generally grown during the Rabi season."

        elif "rice" in question or "paddy" in question:
            answer = "🌾 Rice generally requires good water availability and is commonly grown in Kharif season."

        else:
            answer = "🤖 I'm learning! Please ask about crops, fertilizer, water, irrigation or diseases."

    return render_template(
        "assistant.html",
        answer=answer
    )


# Crop Disease Image Upload
@app.route("/upload", methods=["POST"])
def upload():

    image = request.files.get("crop_image")

    if image and image.filename != "":

        filename = image.filename

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        image.save(filepath)

        return """
    <h1>📷 Crop Image Uploaded Successfully!</h1>
    <p>✅ Your crop photo has been uploaded.</p>
    <p>🤖 Disease detection model will be connected next.</p>
    <a href="/">← Back to Home</a>
    """

    return "Please select a crop image."


if __name__ == "__main__":
    app.run(debug=True)