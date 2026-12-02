from PIL import Image, ImageDraw, ImageFont
import csv
import json

with open("template.json", encoding="utf-8") as file:
    template = json.load(file) # transforms the JSON data into a Python dictionary
# after exiting the with block, template will be a dictionary containing the data from the JSON file
# a file is a collection of data stored on a computer.
# Reading from a file enables us to create independent objects that are separate from the original file.
# template now exists as a dictionary in memory, and we can access its contents using standard dictionary operations.

with open("students.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader) # a list can be iterated through multiple times, while a DictReader object can only be iterated through once.
    # DictReader reads the CSV file and lets you access the data as a dictionary where the keys are the column headers

    note_part = []
    for row in rows:
        for element in template["elements"]:
            if element["column"] == "NOTA":
                note_part.append(float(row[element["column"]]))
    note_part = sorted(set(float(row["NOTA"]) for row in rows), reverse=True) # we sort the grades in descending order and remove duplicates

    for row in rows:

        nota = float(row["NOTA"])
        loc = note_part.index(nota) + 1 # we find the index of the grade in the sorted list and add 1 to get the rank
        if  loc == 1:
            img = Image.open("templates/First Place.png")
        elif loc == 2:
            img = Image.open("templates/Second Place.png")
        elif loc == 3:
            img = Image.open("templates/Third Place.png")
        else:
            img = Image.open("templates/Participation.png")

        draw = ImageDraw.Draw(img)

        for element in template["elements"]:
            if element["type"] == "text":
                field = element["column"]
                x = element["x"]
                y = element["y"]
                font_size = element["fontSize"]

                draw.text(
                    (x, y),
                    row[field],
                    fill= "black",
                    font = ImageFont.truetype("Arial.ttf", font_size)
                )
        img.show() #save(f"generated/{row['NUME']}.png")
        