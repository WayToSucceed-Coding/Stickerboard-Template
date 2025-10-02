from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout

class StickerBoardApp(App):
    def build(self):
        self.main_layout = FloatLayout()
        self.title='Stickerboard'

        # Add Sticker Button
        add_btn = Button(text="Add Sticker", size_hint=(0.15,0.08), pos_hint={'x':0.05,'y':0.88})
        self.main_layout.add_widget(add_btn)

        save_btn = Button(text="Save Board", size_hint=(0.15,0.08), pos_hint={'x':0.22,'y':0.88})
        self.main_layout.add_widget(save_btn)

        return self.main_layout
    
StickerBoardApp().run()