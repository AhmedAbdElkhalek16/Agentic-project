"""
Story Writer Agent using Google Gemini (New SDK)
"""
import os
from typing import Dict
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

class StoryWriterAgent:
    """Agent responsible for writing creative stories"""
    
    def __init__(self):
        """Initialize the Story Writer with Gemini Flash"""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        # Initialize the new client
        self.client = genai.Client(api_key=api_key)
        
        # Use the correct model name for the new SDK
        self.model_name = 'gemini-2.5-flash'  # Updated model name
        
    def write_story(self, topic: str) -> str:
        """
        Generate a creative story based on the topic
        
        Args:
            topic: The story topic/theme
            
        Returns:
            Generated story text
        """
        prompt = f"""
Write a creative, engaging story about {topic}.
The story MUST be between 200 and 300 words.
Include vivid descriptions, dialogue, and a clear beginning, middle, and end.
"""

        
        try:
            # Generate content with the new SDK
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.9,
                    max_output_tokens=1000,
                )
            )
            
            # Extract text from response
            story_text = response.text
            
            if not story_text or story_text.strip() == "":
                raise Exception("Empty story generated")
            
            return story_text.strip()
            
        except Exception as e:
            # Try fallback model if main fails
            print(f"⚠️ Primary model failed, trying fallback...")
            try:
                response = self.client.models.generate_content(
                    model='gemini-1.5-flash',  # Fallback to 1.5
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.9,
                        max_output_tokens=500,
                    )
                )
                return response.text.strip()
            except Exception as fallback_error:
                raise Exception(f"Error generating story: {str(e)}")
    
    def __call__(self, state: Dict) -> Dict:
        """
        Execute the agent (called by LangGraph)
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with story
        """
        topic = state.get("topic", "")
        
        if not topic:
            state["error"] = "No topic provided"
            state["current_step"] = "error"
            return state
        
        try:
            print(f"📝 Writing story about: {topic}")
            print(f"🤖 Using model: {self.model_name}")
            
            story = self.write_story(topic)
            
            print(f"✅ Story generated ({len(story)} characters)")
            print(f"📖 Story preview: {story[:100]}...")
            
            state["story"] = story
            state["current_step"] = "story_written"
            state["error"] = None
            
        except Exception as e:
            print(f"❌ Story writing failed: {str(e)}")
            state["error"] = str(e)
            state["current_step"] = "error"
        
        return state