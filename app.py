
from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>User Registration</title>
</head>
<body>
    <h1>Create an Account</h1>

    {% if message %}
        <p id="message">{{ message }}</p>
    {% endif %}

    <form method="POST">
        <label for="name">Name</label>
        <input id="name" name="name" type="text">

        <br><br>

        <label for="email">Email</label>
        <input id="email" name="email" type="text">

        <br><br>

        <label for="password">Password</label>
        <input id="password" name="password" type="password">

        <br><br>

        <label for="confirm_password">Confirm Password</label>
        <input id="confirm_password" name="confirm_password" type="password">

        <br><br>

        <button type="submit">Register</button>
    </form>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def register():
    message = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or not password or not confirm_password:
            message = "All fields are required."
        elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            message = "Please enter a valid email address."
        elif len(password) < 8:
            message = "Password must contain at least 8 characters."
        elif not re.search(r"[A-Z]", password):
            message = "Password must contain at least one uppercase letter."
        elif not re.search(r"[0-9]", password):
            message = "Password must contain at least one number."
        elif password != confirm_password:
            message = "Passwords do not match."
        else:
            message = "Registration successful!"

    return render_template_string(HTML, message=message)


if __name__ == "__main__":
    app.run(debug=True)
