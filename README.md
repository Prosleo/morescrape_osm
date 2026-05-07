Morescrape_OSM
==============
Uses Overpass to scrape OSM for places that lack a website.

<img width="594" height="342" alt="image" src="https://github.com/user-attachments/assets/4f8be76d-e1b3-40a6-90ab-ff763c3c40ab" />
outdated image, shows tkinter GUI

## Prerequisites:
```
pip install requests pandas openpyxl
```
All the needed python libraries for main.py

```
pip install kivy pillow pygame
```
All the needed python libraries for gui.py

## Overview:

Uses bounding box to sort through buisnesses on OSM
Exports the collected data in XLSX format into a smaller output folder, makes filename unique.
Buisnesses without website are put in,
those with websites or lacking name are filtered out.

## Roadmap: 

~~Will add tkinter gui as seen in screenshot soon~~
~~Im really bad at tkinter and UI so will take a while~~
Working on Kivy GUI, Much simpler to write in. Added first version so use that for now.
The GUI crashes if you pass empty data, this is a known issue but i cba to fix it right now.
