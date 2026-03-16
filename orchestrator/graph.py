"""
LangGraph Workflow for Story Generation
"""
from langgraph.graph import StateGraph, END
from typing import Dict
from state import StoryState
from agents import StoryWriterAgent, ImageGeneratorAgent


class StoryTellerGraph:
    """LangGraph workflow for coordinating story generation"""
    
    def __init__(self):
        """Initialize the workflow graph"""
        self.story_writer = StoryWriterAgent()
        self.image_generator = ImageGeneratorAgent()
        
        # Build the graph
        self.graph = self._build_graph()
        
    def _build_graph(self) -> StateGraph:
        """
        Build the LangGraph workflow
        
        Returns:
            Compiled StateGraph
        """
        # Create the graph
        workflow = StateGraph(StoryState)
        
        # Add nodes
        workflow.add_node("write_story", self.story_writer)
        workflow.add_node("generate_image", self.image_generator)
        
        # Define edges (flow)
        workflow.set_entry_point("write_story")
        workflow.add_edge("write_story", "generate_image")
        workflow.add_edge("generate_image", END)
        
        # Compile the graph
        return workflow.compile()
    
    def run(self, topic: str) -> Dict:
        """
        Execute the workflow
        
        Args:
            topic: Story topic/theme
            
        Returns:
            Final state with story and image
        """
        # Initial state
        initial_state = {
            "topic": topic,
            "story": None,
            "image_url": None,
            "current_step": "starting",
            "error": None
        }
        
        # Run the workflow
        final_state = self.graph.invoke(initial_state)
        
        return final_state