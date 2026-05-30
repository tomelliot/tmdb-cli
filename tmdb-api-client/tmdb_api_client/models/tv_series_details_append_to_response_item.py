from enum import Enum


class TvSeriesDetailsAppendToResponseItem(str, Enum):
    AGGREGATE_CREDITS = "aggregate_credits"
    ALTERNATIVE_TITLES = "alternative_titles"
    CREDITS = "credits"
    EPISODE_GROUPS = "episode_groups"
    EXTERNAL_IDS = "external_ids"
    KEYWORDS = "keywords"
    RECOMMENDATIONS = "recommendations"
    REVIEWS = "reviews"
    SIMILAR = "similar"
    TRANSLATIONS = "translations"

    def __str__(self) -> str:
        return str(self.value)
