from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Registration microservice
@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    phone = data.get("phone", "").strip()
    event = data.get("event", "").strip()
    date = data.get("date", "").strip()

    # Check empty fields
    if not name or not email or not phone or not event or not date:
        return jsonify({
            "success": False,
            "message": "Please fill in all fields."
        })

    # Check phone number
    if not phone.isdigit() or len(phone) != 10:
        return jsonify({
            "success": False,
            "message": "Please enter a valid 10-digit phone number."
        })

    # Successful registration
    return jsonify({
        "success": True,
        "message": "Registration Successful!",
        "name": name,
        "email": email,
        "phone": phone,
        "event": event,
        "date": date
    })


if __name__ == "__main__":
    app.run(debug=True)