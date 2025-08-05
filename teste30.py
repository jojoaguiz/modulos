import pygame
import time
import os

# Caminho do arquivo MP3
arquivo_mp3 = "musica.mp3"  # Substitua pelo nome do seu arquivo

# Verifica se o arquivo existe
if not os.path.exists(arquivo_mp3):
    print(f"Arquivo '{arquivo_mp3}' não encontrado.")
    exit()

# Inicializa o mixer do pygame
pygame.init()
pygame.mixer.init()

# Carrega e reproduz o áudio
pygame.mixer.music.load(arquivo_mp3)
pygame.mixer.music.play()

print(f"Reproduzindo: {arquivo_mp3}")

# Aguarda até o áudio terminar
while pygame.mixer.music.get_busy():
    time.sleep(1)

print("Reprodução finalizada.")
