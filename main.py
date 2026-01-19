from pyscript import document

def generate_message(event=None):
# Radio buttons
    registered = document.querySelector('input[name="registration"]:checked')
    medical = document.querySelector('input[name="registration2"]:checked')

    output = document.getElementById("output")

# Check if both questions are answered
    if not registered or not medical:
        output.innerHTML = "Please answer all questions."
        return

# Eligibility check
    if registered.value == "registered" and medical.value == "registered2":
        level = document.getElementById("level").value

# Team assignment based on grade
        teams = {
            "seven": "Yellow Tigers",
            "eight": "Blue Bears",
            "nine": "Red Bulldogs",
            "ten": "Green Hornets"
        }

        team = teams.get(level, "No Team Assigned")

        output.innerHTML = f"""
        <p class='text-success'><strong>Eligible!</strong></p>
        <p>Your Intramurals Team: <strong>{team}</strong></p>
        """
    else:
        output.innerHTML = """
        <p class='text-danger'><strong>Not Eligible</strong></p>
        <p>Please complete online registration and medical clearance.</p>
        """