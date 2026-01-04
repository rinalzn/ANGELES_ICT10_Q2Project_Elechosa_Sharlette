from pyscript import document

def GWA(event):
    # Get the first and last name
    first = document.getElementById("first").value
    last = document.getElementById("last").value

    name = f"{first} {last}"

    # Subject IDs
    subjects = ["filipino", "english", "math", "science", "ss", "ve", "music", "pe", "tle", "ict", "cat"]

    # Check if any grade input is empty
    for s in subjects:
        if document.getElementById(s).value == "":
            document.getElementById("grades").innerText = "Please add your grades (1-100)"
            document.getElementById("result").innerText = ""
            document.getElementById("passorfail").innerText = ""
            return

    # Convert grades to float
    filipino = float(document.getElementById("filipino").value)
    english = float(document.getElementById("english").value)
    math = float(document.getElementById("math").value)
    science = float(document.getElementById("science").value)
    ss = float(document.getElementById("ss").value)
    ve = float(document.getElementById("ve").value)
    music = float(document.getElementById("music").value)
    pe = float(document.getElementById("pe").value)
    tle = float(document.getElementById("tle").value)
    ict = float(document.getElementById("ict").value)
    cat = float(document.getElementById("cat").value)

    grades_list = [filipino, english, math, science, ss, ve, music, pe, tle, ict, cat]

    # Validate grade range
    if not all(0 <= g <= 100 for g in grades_list):
        document.getElementById("grades").innerText = "Are we sure it exceeds 100 or below 0?"
        document.getElementById("result").innerText = ""
        document.getElementById("passorfail").innerText = ""
        return

    # Calculate GWA
    result = sum(grades_list) / len(grades_list)

    # Display grades
    text = (
        f"Name: {name}\n\n"
        f"Filipino: {filipino}\n"
        f"English: {english}\n"
        f"Math: {math}\n"
        f"Science: {science}\n"
        f"Social Studies: {ss}\n"
        f"Values Education: {ve}\n"
        f"Music and Arts: {music}\n"
        f"PE: {pe}\n"
        f"TLE: {tle}\n"
        f"ICT: {ict}\n"
        f"CAT: {cat}\n"  
    )

    document.getElementById("grades").innerText = text
    document.getElementById("result").innerText = f"Your general weighted average is {result:.2f}"

    # Pass or fail result
    msg = "✅ Passed" if result >= 75 else "❌ Failed"
    document.getElementById("passorfail").innerText = msg