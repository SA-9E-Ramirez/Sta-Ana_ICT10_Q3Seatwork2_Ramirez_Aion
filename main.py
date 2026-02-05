# Seatworkk 2 - Second Quarter
from pyscript import display, document


def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display(f'You aren\'t even registered, nerd.', target='output')
    elif clearance != 'cleared':
        display(f'Visit the clinic to get your med clearance first.', target='output')
    elif section == 'emerald':
        display(f'Yup, you\'re good. Your team is ...', target='output')
        document.getElementById("image").innerHTML = "Place the image tag here"
    elif section == 'ruby':
        display(f'Yup, you\'re good. Your team is ...', target='output')
        document.getElementById("image").innerHTML = "Place the image tag here"
    elif section == 'sapphire':
        display(f'Yup, you\'re good. Your team is ...', target='output')
        document.getElementById("image").innerHTML = "Place the image tag here"
    else: 
        display(f'Yup, you\'re good. Your team is ...', target='output')
        document.getElementById("image").innerHTML = "Place the image tag here"