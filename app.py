from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory "database"
applications = []


# Route 1: Application form
@app.route("/apply")
def apply():
    return render_template("apply.html")


# Route 2: Handle form submission
@app.route("/submit-application", methods=["POST"])
def submit_application():
    name = request.form.get("name")
    email = request.form.get("email")
    position = request.form.get("position")

    applications.append({"name": name, "email": email, "position": position})

    return redirect(url_for("application_status"))


# Route 3: Confirmation page
@app.route("/application-status")
def application_status():
    return render_template("application_status.html")


# Route 4: List applications with filtering
@app.route("/applications")
def view_applications():
    position = request.args.get("position")
    if position:
        filtered = [a for a in applications if a["position"].lower() == position.lower()]
    else:
        filtered = applications
    return render_template("applications.html", applications=filtered)


# Route 5: Individual applicant page
@app.route("/applicant/<name>")
def applicant(name):
    for a in applications:
        if a["name"].lower() == name.lower():
            return render_template("applicant.html", applicant=a)
    return "<h3>❌ Applicant not found</h3>"


if __name__ == "__main__":
    app.run(debug=False)
