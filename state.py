"""
State Management for Story Teller
"""
from typing import TypedDict, Optional

class StoryState(TypedDict):
    """State structure for the story generation workflow"""
    
    # Input
    topic: str
    
    # Story Writer Output
    story: Optional[str]
    
    # Image Generator Output
    image_url: Optional[str]
    
    # Status
    current_step: str
    error: Optional[str]