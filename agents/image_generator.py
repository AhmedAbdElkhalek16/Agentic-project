"""
Image Generator Agent using Hugging Face (Free API)
"""
import os
import requests
import time
import base64
from typing import Dict
from io import BytesIO
from dotenv import load_dotenv

load_dotenv()

class ImageGeneratorAgent:
    """Agent responsible for generating images from story descriptions"""
    
    def __init__(self):
        """Initialize the Image Generator with Hugging Face API"""
        api_token = os.getenv("HUGGINGFACE_API_TOKEN")
        if not api_token:
            raise ValueError("HUGGINGFACE_API_TOKEN not found in environment variables")
        
        self.api_token = api_token
        
        # Using FLUX.1-schnell (fast and free!)
        self.api_url = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
        
        self.headers = {"Authorization": f"Bearer {api_token}"}
        
    def generate_image(self, story: str) -> str:
        """
        Generate an image based on the story
        
        Args:
            story: The generated story text
            
        Returns:
            Base64 encoded image data with data URI prefix
        """
        # Extract a short prompt from the story
        prompt = self._create_image_prompt(story)
        
        print(f"🎨 Generating image with Hugging Face (FLUX.1)...")
        print(f"📝 Prompt: {prompt[:80]}...")
        
        try:
            # Call Hugging Face Inference API
            payload = {
                "inputs": prompt,
            }
            
            max_retries = 5
            for attempt in range(max_retries):
                response = requests.post(
                    self.api_url, 
                    headers=self.headers, 
                    json=payload,
                    timeout=120  # 2 minutes timeout
                )
                
                if response.status_code == 200:
                    # Convert image bytes to base64
                    image_bytes = response.content
                    image_base64 = base64.b64encode(image_bytes).decode('utf-8')
                    
                    print(f"✅ Image generated successfully! (Size: {len(image_bytes)} bytes)")
                    
                    # Return as data URI for easy display
                    return f"data:image/png;base64,{image_base64}"
                
                elif response.status_code == 503:
                    # Model is loading (cold start)
                    try:
                        error_data = response.json()
                        estimated_time = error_data.get('estimated_time', 20)
                        print(f"⏳ Model is loading... waiting {estimated_time}s (attempt {attempt + 1}/{max_retries})")
                        time.sleep(estimated_time)
                    except:
                        print(f"⏳ Model is loading... (attempt {attempt + 1}/{max_retries})")
                        time.sleep(20)
                    continue
                
                else:
                    # Other error
                    try:
                        error_msg = response.json().get('error', 'Unknown error')
                    except:
                        error_msg = response.text
                    
                    print(f"⚠️ API returned {response.status_code}: {error_msg}")
                    
                    if attempt < max_retries - 1:
                        print(f"🔄 Retrying... (attempt {attempt + 2}/{max_retries})")
                        time.sleep(10)
                        continue
                    else:
                        raise Exception(f"API Error {response.status_code}: {error_msg}")
            
            raise Exception("Model failed to respond after multiple retries")
                
        except Exception as e:
            raise Exception(f"Error generating image: {str(e)}")
    
    def _create_image_prompt(self, story: str) -> str:
        """
        Create a concise image generation prompt from the story
        
        Args:
            story: Full story text
            
        Returns:
            Optimized prompt for image generation
        """
        # Take first 100 characters and clean it
        short_story = story[:300].strip()
        
        # Remove incomplete sentences
        if '.' in short_story:
            short_story = short_story[:short_story.rfind('.')+1]
        
        # Create detailed prompt (FLUX works better with simpler prompts)
        prompt = (
            f"{short_story} "
            f"digital illustration, vibrant colors, detailed, high quality"
        )
        
        return prompt
    
    def __call__(self, state: Dict) -> Dict:
        """
        Execute the agent (called by LangGraph)
        
        Args:
            state: Current workflow state
            
        Returns:
            Updated state with image data
        """
        story = state.get("story", "")
        
        print(f"\n📊 Image Generator State Check:")
        print(f"   - Story exists: {bool(story)}")
        print(f"   - Story length: {len(story) if story else 0}")
        
        if not story or story.strip() == "":
            error_msg = "No story available for image generation"
            print(f"❌ {error_msg}")
            state["error"] = error_msg
            state["current_step"] = "error"
            return state
        
        try:
            image_data = self.generate_image(story)
            state["image_url"] = image_data
            state["current_step"] = "image_generated"
            state["error"] = None
            
            print(f"✅ Image added to state")
            
        except Exception as e:
            print(f"❌ Image generation failed: {str(e)}")
            # Don't fail the whole workflow - just skip image
            state["image_url"] = None
            state["error"] = None  # Clear error to continue
            state["current_step"] = "completed_without_image"
            
            print(f"⚠️ Continuing without image...")
        
        return state