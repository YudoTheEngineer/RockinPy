from kivymd.app import MDApp
from kivy.uix.label import Label

class RockinPyApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Red"
        return Label(
            text="[b]RockinPy[/b] is Ready!",
            markup=True,
            font_size="24sp"
        )

if __name__ == "__main__":
    RockinPyApp().run()