import os
os.environ['KIVY_WINDOW'] = 'pygame'
# My mac does not support the default 'sdl2' window so i set it up to use 'pygame'

# Importing Kivy modules
from kivy.app import App
# GridLayout for the main layout since i dont know anything else
from kivy.uix.gridlayout import GridLayout
# Water this is obvious
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
# This is to pass things along to my scraper
from main import data_osm
from main import process_data

class BboxCollection(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # 2 columns for label and text input
        self.cols = 2

        # Labels for instructions with size hints for legibality
        self.add_widget(Label(text='Put coordinates up to 4 decimals \n in the bbox coordinates below', size_hint_x=0.4))
        self.add_widget(Label(text='Format it like this positive: 51.4583 \n and for negative: -0.2323', size_hint_x=0.4))

        # Only annotating one block since its same stuff in the other 3
        # Label to tell you which type of coordinate you need to enter
        self.add_widget(Label(text='South Latitude'))
        # Text input for the south latitude coordinate
        self.south=TextInput()
        # GUI widget
        self.add_widget(self.south)

        # Same things are below for the other 3 coordinates just with different names

        self.add_widget(Label(text='West Longitude'))
        self.west=TextInput()
        self.add_widget(self.west)

        self.add_widget(Label(text='North Latitude'))
        self.north=TextInput()
        self.add_widget(self.north)

        self.add_widget(Label(text='East Longitude'))
        self.east=TextInput()
        self.add_widget(self.east)

        # code to submit stuff below
        self.submit = Button(text='Submit', on_press=self.submit_bbox)
        self.add_widget(self.submit)

        self.run = Button(text='Run', on_press=self.run_scraper)
        self.add_widget(self.run)

    def submit_bbox(self, instance):
        try:
            south = float(self.south.text)
            west = float(self.west.text)
            north = float(self.north.text)
            east = float(self.east.text)

            bbox = {
                "south": south,
                "west": west,
                "north": north,
                "east": east
            }

            print(bbox)
        except ValueError:
            print("Please fill in all fields with valid numbers!")

    def run_scraper(self, instance):
        data_osm(bbox)
        process_data()


# Main app class
class MyApp(App):
    def build(self):
        return BboxCollection()

# Build and run the app
if __name__ == '__main__':
    MyApp().run()
