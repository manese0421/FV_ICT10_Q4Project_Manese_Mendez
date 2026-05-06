from pyscript import display, document
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import matplotlib.pyplot as plt

def check_attendance(e):
    output = document.getElementById('output')
    output.innerHTML = ""
    output.style.display = "block"

    mon = document.getElementById('Mon').value
    tue = document.getElementById('Tue').value
    wed = document.getElementById('Wed').value
    thu = document.getElementById('Thu').value
    fri = document.getElementById('Fri').value

    absences = [
        int(mon or 0),
        int(tue or 0),
        int(wed or 0),
        int(thu or 0),
        int(fri or 0)
    ]

    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']

    plt.plot(days, absences, marker='o')

    plt.title("Student Absences")
    plt.xlabel("Days of the Week")
    plt.ylabel("Number of Absences")

    plt.tight_layout()  # 👈 keeps everything inside

    display(plt.gcf(), target="output")