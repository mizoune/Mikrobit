from microbit import *
import music

# Úvodní obrázek (spustí se jen jednou)
display.show(Image.HAPPY)

while True:
    
    # Tlačítko A → srdce
    if button_a.is_pressed():
        display.show(Image.HEART)
    
    # Tlačítko B → text
    if button_b.was_pressed():
        display.scroll("AHOJ")
    
    # Zatřesení → zvuk
    if accelerometer.was_gesture("shake"):
        music.play(music.BA_DING)
    
    # Krátká pauza (důležité pro stabilitu)
    sleep(100)
