Morescrape_OSM
==============
Uses Overpass to scrape OSM for places that lack a website.

<img width="594" height="342" alt="image" src="https://github.com/user-attachments/assets/4f8be76d-e1b3-40a6-90ab-ff763c3c40ab" />


## Prerequisites:
```
pip install requests pandas openpyxl
```
All the needed python libraries

## Overview:

Uses bounding box to sort through buisnesses on OSM
Exports the collected data in XLSX format into a smaller output folder, makes filename unique.
Buisnesses without website are put in,
those with websites or lacking name are filtered out.

## Roadmap: 

Will add tkinter gui as seen in screenshot soon
Im really bad at tkinter and UI so will take a while
