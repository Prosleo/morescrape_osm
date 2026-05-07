Morescrape_OSM
==============
Uses Overpass to scrape OSM for places that lack a website.

<img width="643" height="492" alt="image" src="https://github.com/user-attachments/assets/2f3fdbc4-e947-4dfe-a37b-bfd49dbc924d" />


## Prerequisites:
```
pip install requests pandas openpyxl
```
All the needed python libraries for main.py

```
pip install kivy pillow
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
Kivy GUI Complete! Works fine! In theory should work PERFECT! have not tested much!
