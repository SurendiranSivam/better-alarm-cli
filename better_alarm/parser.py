import dateparser
from datetime import datetime
from typing import Optional

def parse_time(time_str: str) -> Optional[datetime]:
    """
    Parses a natural language time string into a datetime object.
    Returns None if parsing fails.
    """
    settings = {'PREFER_DATES_FROM': 'future'}
    parsed = dateparser.parse(time_str, settings=settings)
    
    return parsed
