from reportlab.pdfgen import canvas
from flask import send_file
from fileinput import filename
from datetime import datetime
import joblib
from flask import Flask, render_template, request
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from flask import send_from_directory

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"   
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

model = load_model("models/image_model.h5")

text_model = joblib.load("models/text_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

classes = [
    "earthquake",
    "fire",
    "flood",
    "normal"
    
]

history = []
last_prediction = "N/A"
last_confidence = "N/A"
last_risk = "N/A"
last_location = "N/A"
last_detection_time = "N/A"
last_safety_tips = []
last_image_path = None

@app.route("/", methods=["GET", "POST"])
def home():         
        prediction = None
        confidence = None
        filename = None
        risk = None
        alert = None
        incident_summary = ""
        global last_prediction, last_confidence, last_risk
        global last_location, last_detection_time
        global last_safety_tips, last_image_path
        global history
        safety_tips = []
        prediction = None
        confidence = None
        filename = None
        risk = None
        alert = None
        incident_summary = ""

        text_result = None
        location = ""
        detection_time = ""
        text_confidence = None
        tweet = ""
        prediction_text = None
        prediction_text = None
        tweet_vector = None
        probability = None  

        scores = {
            "earthquake": 0,
            "fire": 0,
            "flood": 0,
            "normal": 0
        }

        if request.method == "POST":
            file = request.files.get("image")
            tweet = request.form.get("tweet", "").strip()
            location = request.form.get("location", "")
            print("FORM DATA:", request.form)
            print("TWEET:", tweet)
            # IMAGE ANALYSIS

            if file and file.filename != "":

                filepath = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    file.filename
                )
                global last_image_path
                last_image_path = filepath

                file.save(filepath)

                last_image_path = filepath

                filename = file.filename

                img = image.load_img(
                    filepath,
                    target_size=(128, 128)
                )

                img_array = image.img_to_array(img)

                img_array = np.expand_dims(
                    img_array,
                    axis=0
                )

                img_array = img_array / 255.0

                pred = model.predict(img_array)

                scores = {
                    "earthquake": round(float(pred[0][0]) * 100, 2),
                    "fire": round(float(pred[0][1]) * 100, 2),
                    "flood": round(float(pred[0][2]) * 100, 2),
                    "normal": round(float(pred[0][3]) * 100, 2)
                }

                prediction = classes[np.argmax(pred)]

                confidence = round(
                    float(np.max(pred)) * 100,
                    2
                )
                detection_time = datetime.now().strftime(
                    "%d-%b-%Y %I:%M:%S %p"
                    )
                print("PREDICTION =", prediction)
                print("CONFIDENCE =", confidence)
        if prediction == "normal":
            risk = "LOW"
        else:
           if confidence is not None:

            if confidence >= 80:
                risk = "HIGH"

            elif confidence >= 50:
                risk = "MEDIUM"

            else:
                risk = "LOW"

    # Incident Summary
        if prediction == "fire":
            incident_summary = (
            f"Fire detected with {confidence}% confidence. "
            f"Risk level is {risk}. Immediate response is recommended."
        )

        elif prediction == "flood":
            incident_summary = (
            f"Flood detected with {confidence}% confidence. "
            f"Move to higher ground and avoid flooded roads."
        )

        elif prediction == "earthquake":
            incident_summary = (
            f"Earthquake detected with {confidence}% confidence. "
            f"Stay away from damaged structures and follow safety procedures."
        )

        else:
            incident_summary = (
            f"No disaster detected. Risk level is {risk}."
        )

        last_prediction = prediction
        last_confidence = confidence
        last_risk = risk
        last_location = location
        last_detection_time = detection_time
        last_safety_tips = safety_tips
        if prediction is not None and confidence is not None:
            print("PREDICTION =", prediction)
            print("CONFIDENCE =", confidence)
            print("RISK =", risk)

            history.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "prediction": prediction,
            "confidence": confidence,
            "risk": risk
        })
        if len(history) > 10:
            history.pop(0)

            print("HISTORY =", history)
                # TEXT ANALYSIS
        if tweet and tweet.strip() != "":
                print("Tweet Received:", tweet)
                tweet_vector = vectorizer.transform([tweet])

                prediction_text = text_model.predict(
            tweet_vector
            )[0]

                probability = text_model.predict_proba(
            tweet_vector
            )[0]

                text_confidence = round(
            max(probability) * 100,
            2
            )
        if prediction_text == 1:
                text_result = "🚨 Disaster Related Text Detected"
        else:
                text_result = "✅ Normal Text"

                print("TEXT RESULT =", text_result)
                fire_count = len(
            [x for x in history if x["prediction"] == "fire"]
            )

                flood_count = len(
            [x for x in history if x["prediction"] == "flood"]
            )

                earthquake_count = len(
            [x for x in history if x["prediction"] == "earthquake"]
            )

                normal_count = len(
            [x for x in history if x["prediction"] == "normal"]
            )
                labels = ["Fire", "Flood", "Earthquake", "Normal"]

                values = [
            fire_count,
            flood_count,
            earthquake_count,
            normal_count
            ]   
            
                fire_count = len(
            [x for x in history if x["prediction"] == "fire"]
        )

                flood_count = len(
            [x for x in history if x["prediction"] == "flood"]
        )

                earthquake_count = len(
            [x for x in history if x["prediction"] == "earthquake"]
        )

                normal_count = len(
            [x for x in history if x["prediction"] == "normal"]
        )
                print("PREDICTION BEFORE SAFETY =", prediction)
        if prediction == "fire":

            safety_tips = [
                "Call emergency services immediately",
                "Leave the building safely",
                "Avoid smoke inhalation",
                "Use stairs instead of elevators"
            ]

        elif prediction == "flood":

            safety_tips = [
                "Move to higher ground immediately",
                "Avoid walking through flood water",
                "Keep emergency supplies ready",
                "Follow local evacuation orders"
            ]

        elif prediction == "earthquake":

            safety_tips = [
                "Drop, Cover and Hold On",
                "Stay away from windows",
                "Move to open area after shaking stops",
                "Check for injuries and hazards"
            ]

        else:

            safety_tips = [
                "No immediate danger detected"
            ]
        print("FINAL SAFETY TIPS =", safety_tips)

        last_safety_tips = safety_tips
        last_location = location
        last_detection_time = datetime.now().strftime("%d-%b-%Y %I:%M:%S %p")

        print("LOCATION =", last_location)
        print("SAFETY =", last_safety_tips)
        print("INCIDENT SUMMARY =", incident_summary)        
        print("TEST BEFORE RETURN")      

        return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        risk=risk,
        alert=alert,
        filename=filename,
        scores=scores,
        text_result=text_result,
        text_confidence=text_confidence,
        tweet=tweet,
        safety_tips=safety_tips,
        severity=confidence,
        history=history,
        incident_summary=incident_summary,
        fire_count=fire_count,
        flood_count=flood_count,
        earthquake_count=earthquake_count,
        normal_count=normal_count,
        location=location,
        detection_time=detection_time,
    )
@app.route("/download_report")
def download_report():

    pdf_file = "disaster_report.pdf"

    c = canvas.Canvas(pdf_file)

    c.setFont("Helvetica-Bold", 24)
    c.drawString(100, 800, "AI Disaster Detection Report")

    c.setFont("Helvetica", 12)

    c.drawString(50, 730, f"Prediction: {last_prediction}")
    c.drawString(50, 700, f"Confidence: {last_confidence}%")
    c.drawString(50, 670, f"Risk Level: {last_risk}")

    c.drawString(50, 630, f"Location: {last_location}")
    c.drawString(50, 600, f"Detection Time: {last_detection_time}")

    # IMAGE
    if last_image_path:
        c.drawImage(
        last_image_path,
        180,
        350,
        width=250,
        height=180
    )

    c.drawString(50, 280, "Safety Tips:")

    y = 280
    for tip in last_safety_tips:
        c.drawString(70, y, "- " + tip)
        y -= 25
        # Emergency Contacts
    c.drawString(50, 150, "Emergency Contacts")
    c.drawString(70, 120, "Police : 100")
    c.drawString(70, 100, "Fire Brigade : 101")
    c.drawString(70, 80, "Ambulance : 102")
    c.drawString(70, 60, "National Emergency : 112")

    c.save()

    return send_file(
        pdf_file,
        as_attachment=True
    )
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename
    )

if __name__ == "__main__":
    app.run(debug=True)