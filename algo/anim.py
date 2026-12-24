from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout  # 1. Changed to FloatLayout
from kivy.animation import Animation

class AnimatedButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def start_animation(self):
        # 2. Capture the actual starting values right when clicked
        start_color = self.background_color
        start_size_h = self.size_hint
        start_pos_hint = self.pos_hint.copy() if self.pos_hint else {}
        start_font_size = self.font_size

        # 3. Build the animation chain dynamically
        animate = Animation(background_color=(1, 0, 1, 1))
        
        # 4. These vertical movements will now work perfectly in a FloatLayout
        animate += Animation(pos_hint={'center_x': 0.5, 'center_y': 0.9}, background_color=(0, 0, 1, 1))
        animate += Animation(pos_hint={'center_x': 0.5, 'center_y': 0.1}, background_color=(1, 0, 1, 1))
        # 5. Reset to the original captured layout parameters
        back = Animation(background_color=start_color, size_hint=start_size_h, pos_hint=start_pos_hint, font_size=start_font_size)

        final_animation = animate + back
        final_animation.repeat = True
        final_animation.start(self)

class MyApp(App):
    def build(self):
        # Set an explicit initial pos_hint so the button starts centered
        btn = AnimatedButton(
            text='Нажми меня.', 
            size_hint=(0.3, 0.3), 
            pos_hint={'center_x': 0.5, 'center_y': 0.5}, 
            font_size=22
        )
        btn.on_press = btn.start_animation 
                                     
        # Using FloatLayout to allow unrestricted positioning
        layout = FloatLayout()
        layout.add_widget(btn)
        return layout

if __name__ == '__main__':
    MyApp().run()
