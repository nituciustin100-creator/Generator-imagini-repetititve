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
    #DictReader reads the CSV file and lets you access the data as a dictionary where the keys are the column headers

    for row in reader:
        
        image = Image.open("templates/diploma.png")
        draw = ImageDraw.Draw(image)

        for element in template["elements"]:
            if element["type"] == "text":
                field = element["column"]
                value = row[field]
                x = element["x"]
                y = element["y"]
                font_size = element["fontSize"]

                draw.text(
                    (x, y),
                    value,
                    fill= "black",
                    font = ImageFont.truetype("Arial.ttf", font_size)
                )

        image.save(f"generated/{row['NUME']}.png")