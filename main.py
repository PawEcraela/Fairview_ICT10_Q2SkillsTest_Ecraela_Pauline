from pyscript import document

club_info = {
    "glee": {
        "Name": "Glee Club",
        "Description": "A club for singing enthusiasts.",
        "Meeting Dates": "Monday, Friday | 3:00pm–4:30pm",
        "Location": "HS Music Room",
        "No. of Members": 28,
        "Moderator": "Sir Denver Martin"
    },
    "band": {
        "Name": "Band Club",
        "Description": "A club for instrumental music lovers.",
        "Meeting Dates": "Monday, Tuesday, Wednesday | 3:00pm–4:30pm",
        "Location": "Marching Band Room",
        "No. of Members": 42,
        "Moderator": "Mr. Emilio Alumno"
    },
    "ss": {
        "Name": "Social Studies Club",
        "Description": "A club for students interested in social studies.",
        "Meeting Dates": "Tuesday, Thursday | 3:00pm–4:00pm",
        "Location": "Room 409",
        "No. of Members": 21,
        "Moderator": "Mr. Roberto Lim"
    },
    "math": {
        "Name": "Math Club",
        "Description": "A club for math enthusiasts.",
        "Meeting Dates": "Monday | 2:30pm–4:30pm",
        "Location": "Room 404",
        "No. of Members": 16,
        "Moderator": "Mr. Gabuya"
    },
    "basketball": {
        "Name": "Basketball Club",
        "Description": "A club for basketball lovers.",
        "Meeting Dates": "Monday | 3:00pm–5:00pm",
        "Location": "Quadrangle",
        "No. of Members": 16,
        "Moderator": "Mr. Ruiz"
    },
    "volleyball": {
        "Name": "Volleyball Club",
        "Description": "A club for volleyball lovers.",
        "Meeting Dates": "Wednesday | 3:00pm–4:00pm",
        "Location": "Quadrangle",
        "No. of Members": 23,
        "Moderator": "Mr. Ruiz"
    }
}

def showselectedclub(event):
    selected = document.getElementById("clubs").value # this will get the selected value from the dropdown
    info = club_info.get(selected) # this is going to get the club info frm the selected value
    output = document.getElementById("result") # the info will display at the output div

    if info:
        details = (
            f"Name: {info['Name']}\n"
            f"Description: {info['Description']}\n"
            f"Meeting Dates: {info['Meeting Dates']}\n"
            f"Location: {info['Location']}\n"
            f"No. of Members: {info['No. of Members']}\n"
            f"Moderator: {info['Moderator']}"
        )
    else:
        details = "Club information not found." # In case no club is selected

    output.innerText = details 
