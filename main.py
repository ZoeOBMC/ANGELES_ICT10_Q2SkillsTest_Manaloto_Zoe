from pyscript import document
clubs = {
    "Chess Club": {
        "Category": "Academic",
        "Description": "A club for chess enthusiasts of all skill levels.",
        "Meeting Time": "Every Wednesday 3:30-5:00 PM",
        "Location": "Room 405",
        "Moderator": "Mr. Santos",
        "Members": 20
    },
    "Science Club": {
        "Category": "Academic",
        "Description": "Exploring experiments, research, and science fairs.",
        "Meeting Time": "Every Friday 4:00-5:30 PM",
        "Location": "Lab 201",
        "Moderator": "Ms. Cruz",
        "Members": 25
    },
    "Music Club": {
        "Category": "Arts",
        "Description": "For students who love singing, playing instruments, and performing.",
        "Meeting Time": "Every Monday 3:00-4:30 PM",
        "Location": "Music Room",
        "Moderator": "Mr. Reyes",
        "Members": 30
    }
}

def display_club_info(club_name):
    if club_name in clubs:
        info = clubs[club_name]
        print(f"Club Name: {club_name}")
        for key, value in info.items():
            print(f"{key}: {value}")
