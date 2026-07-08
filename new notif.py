from winotify import Notification, audio
import pygame
#readme

# --- Notification setup ---
toast = Notification(
    app_id="GeishaGang",
    title="Hey dude",
    msg="Bet you don't wanna miss this!",
    duration="long",
    icon= r"c:\Users\BISWAS\Downloads\snake\moon.png"
)

# Add a button that opens a website
toast.add_actions(label="Open", launch="https://in.pinterest.com/pin/618119117651759893/")

# Optional built-in audio
# toast.audio = audio.Default
# Show the notification
toast.show()

# --- Custom sound with pygame ---
pygame.mixer.init()
pygame.mixer.music.load(r"c:\Users\BISWAS\Downloads\snake\universfield-new-notification-033-480571.mp3")  # replace with your own file
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pass
