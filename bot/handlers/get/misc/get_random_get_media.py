
import os
import random
from typing import IO


def get_random_get_media() -> IO:
    cwd = os.getcwd()
    medias_path = os.path.join(cwd, 'bot', 'handlers', 'get', 'media', 'get')
    medias = os.listdir(medias_path)
    random_media_name = random.choice(medias)
    random_media_path = os.path.join(medias_path, random_media_name)
    return open(random_media_path, 'rb')
