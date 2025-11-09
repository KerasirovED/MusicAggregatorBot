import logging

from yandex_music import ClientAsync

LOG = logging.getLogger(__name__)


__client__ = None


async def get_client(token: str = None) -> ClientAsync:
    global __client__

    if __client__ is None or token is not None:
        try:
            __client__ = await ClientAsync(token).init()
        except:
            __client__ = ClientAsync()

    return __client__


async def get_song_name(album, track) -> str | None:
    client = await get_client()

    tracks = await client.tracks(f"{track}:{album}")

    if len(tracks) == 0:
        return None

    track = tracks.pop()

    artists = ", ".join(track.artists_name())
    song = track.title

    return f"{artists} — {song}"

# #
# # @deprecated
# # def get_song_name(link: str) -> str:
# #     metadata = get_metadata(link)
# #     song_data = json.loads(metadata)
# #
# #     LOG.info(song_data)
# #     try:
# #         song_artist = song_data["byArtist"]["name"]
# #     except ValueError:
# #         raise ValueError("Чертова Яндекс музыка снова выдает битые данные.\n"
# #                          "Чтобы загружить песню из Яндекс музыки вручную, "
# #                          "спользуй комманду /add <artist_name> <song_name> <link: optional>")
# #
# #     song_name = song_data["name"]
# #     song_type = song_data["@type"]
# #
# #     result = f"{song_artist} — {song_name}"
# #
# #     if song_type == "MusicAlbum":
# #         result += " (Альбом)"
# #
# #     return result
# #
# #
# # def get_metadata(link: str) -> str:
# #     response = requests.get(link)
# #     song_page = BeautifulSoup(response.text, features="html.parser")
# #     song_data_tag = song_page.find("script", {"class": "light-data"})
# #
# #     if song_data_tag is None:
# #         raise Exception("Song metadata does not found!")
# #
# #     return song_data_tag.text
