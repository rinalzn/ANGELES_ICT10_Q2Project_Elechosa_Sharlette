from pyscript import document

club_data = {
    "commarts": {
        "name": "Communication and Arts Club",
        "description": "Enhance communication, creativity, and artistic skills.",
        "time": "Every Thursday 3:00-5:00 PM",
        "location": "N/A",
        "advisor": "Mr. Alegrid",
        "members": 16,
        "category": "Extracurricular"
    },

    "robotics": {
        "name": "Robotics Club",
        "description": "Design, build, and program robots for competitions.",
        "time": "Every Tuesday 3:45-5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Pasco",
        "members": 18,
        "category": "Extracurricular"
    },

    "glee": {
        "name": "Glee Club",
        "description": "Enhance vocal technique, musical creativity, and performance skills.",
        "time": "Every Tuesday 2:30-3:30 PM",
        "location": "Music Room", 
        "advisor": "Ms. Aguirre",
        "members": 30,
        "category": "Extracurricular"
    },

    "math": {
        "name": "Math Club",
        "description": "Enhance problem-solving, logical thinking, and analytical skills.",
        "time": "Every Wednesday 2:30-3:30",
        "location": "N/A",
        "advisor": "Ms. Cristobal",
        "members": 20,
        "category": "Academic"
    },

    "science": {
        "name": "Science Club",
        "description": "Enhance scientific curiosity, critical thinking, and experimental skills through hands-on experiments.",
        "time": "Every Monday 2:30-4:30",
        "location": "Science Lab",
        "advisor": "Ms. Galang",
        "members": 16,
        "category": "Academic"
    },

    "hellfire": {
        "name": "Hellfire Club",
        "description": "Develop creativity, strategy, and teamwork through tabletop role-playing games and epic storytelling.",
        "time": "N/A",
        "location": "Hawkins High",
        "advisor": "Eddie Munson",
        "members": 9,
        "category": "Extracurricular"
    }
}

def club(event):
    selected = document.getElementById("clubs").value
    club = club_data[selected]

    text = (
        f"{club['name']}\n\n"
        f"Description: {club['description']}\n"
        f"Meeting Time: {club['time']}\n"
        f"Location: {club['location']}\n"
        f"Advisor: {club['advisor']}\n"
        f"Number of Members: {club['members']}\n"
        f"Category: {club['category']}"
    )

    document.getElementById("information").innerText = text
