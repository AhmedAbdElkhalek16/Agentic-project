"""
Main Orchestrator for Story Teller
"""
from .graph import StoryTellerGraph
from typing import Dict


class Orchestrator:
    """Main orchestrator coordinating all agents"""
    
    def __init__(self):
        """Initialize the orchestrator"""
        self.graph = StoryTellerGraph()
    
    def generate_story(self, topic: str) -> Dict:
        """
        Generate a complete story with image
        
        Args:
            topic: Story topic/theme
            
        Returns:
            Dictionary containing story, image_url, and status
        """
        if not topic or not topic.strip():
            return {
                "success": False,
                "error": "Please provide a topic for the story"
            }
        
        try:
            # Run the workflow
            result = self.graph.run(topic)
            
            # Check for errors
            if result.get("error"):
                return {
                    "success": False,
                    "error": result["error"]
                }
            
            # Return success result
            return {
                "success": True,
                "topic": result["topic"],
                "story": result["story"],
                "image_url": result["image_url"],
                "current_step": result["current_step"]
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Orchestrator error: {str(e)}"
            }