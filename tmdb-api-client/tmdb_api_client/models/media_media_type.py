from enum import Enum


class MediaMediaType(str, Enum):
    MEDIA_TYPE_MOVIE = "movie"
    MEDIA_TYPE_PERSON = "person"
    MEDIA_TYPE_TV = "tv"

    def __str__(self) -> str:
        return str(self.value)
