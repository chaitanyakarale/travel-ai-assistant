
from typing import List, Optional, TypedDict


class TravelState(TypedDict, total=False):

    user_query: str
    history: List[str]
    route: Optional[str]
    city: Optional[str]
    weather_data: Optional[str]
    final_answer: Optional[str]