from winotify import Notification, audio
import pygame



toast = Notification(
    app_id="MyApp",
    title="Hey dude",
    msg="Bet you don't wanna miss this!",
    duration="long",
    icon= r"C:\Users\BISWAS\Pictures\Screenshots.png"
)

toast.add_actions(label="Open", launch="https://in.pinterest.com/pin/618119117651759893/")
toast.set_audio(audio.Default, loop=False)
toast.show()


pygame.mixer.init()
pygame.mixer.music.load(r"C:\Users\BISWAS\Downloads\snake\universfield-new-notification-033-480571.mp3")  
pygame.mixer.music.play()


while pygame.mixer.music.get_busy():
    pass
