import json

import matplotlib.pyplot as plt
import requests

# Step 1: Choose the location by setting its latitude and longitude.
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Step 2: Put the location and the requested weather measurement into the API URL.
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Step 3: Ask the weather service for data, then convert its JSON response to Python values.
response = requests.get(url)
data = response.json()

# Step 4: Print the full response as indented JSON so it is easier to read.
print(json.dumps(data, indent=2))

# Step 5: Make table rows from the response's key-value pairs.
# Convert nested lists or dictionaries to JSON text; convert other values to text.
table_data = [
    [
        key,
        json.dumps(value) if isinstance(value, (dict, list)) else str(value),
    ]
    for key, value in data.items()
]

# Step 6: Create a figure and axes; make the figure taller if there are more rows.
fig, ax = plt.subplots(figsize=(10, max(2, 0.45 * len(table_data) + 1)))

# Step 7: Hide chart axes because this figure is showing a table, not a graph.
ax.axis("off")
ax.set_title("Weather API Response")

# Step 8: Draw the rows with "Field" and "Value" column headings.
table = ax.table(
    cellText=table_data,
    colLabels=["Field", "Value"],
    colWidths=[0.3, 0.7],
    cellLoc="left",
    loc="center",
)

# Step 9: Keep the text readable, add row spacing, and fit the table in the figure.
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1, 1.4)
fig.tight_layout()

# Step 10: Save the table image as weather_data.png in the current working directory.
fig.savefig("weather_data.png", bbox_inches="tight")
plt.close(fig)