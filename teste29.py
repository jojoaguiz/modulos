import vlc
import time

# Link direto para o arquivo MP3
url = "https://prosearch.tribeofnoise.com/artists/show/77505/44331"  # Substitua pelo seu link

# Cria o player e toca
player = vlc.MediaPlayer(url)
player.play()

print("Reproduzindo música...")

# Aguarda enquanto a música toca
while player.is_playing():
    time.sleep(1)

print("Reprodução finalizada.")
