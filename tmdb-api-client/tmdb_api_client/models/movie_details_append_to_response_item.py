from enum import Enum


class MovieDetailsAppendToResponseItem(str, Enum):
    ALTERNATIVE_TITLES = "alternative_titles"
    CREDITS = "credits"
    EXTERNAL_IDS = "external_ids"
    KEYWORDS = "keywords"
    RECOMMENDATIONS = "recommendations"
    RELEASE_DATES = "release_dates"
    REVIEWS = "reviews"
    SIMILAR = "similar"
    TRANSLATIONS = "translations"

    def __str__(self) -> str:
        return str(self.value)
