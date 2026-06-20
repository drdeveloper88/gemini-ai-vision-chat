"""
Gemini Vision API Wrapper Class
Handles all interactions with Google Gemini AI for image analysis and text processing.
"""

import os
from typing import Optional
from google import genai
from PIL.Image import Image


class GeminiVisionClient:
    """
    A client wrapper for Google Gemini API with vision and text capabilities.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Gemini client.
        
        Args:
            api_key (str, optional): Google API key. If not provided, uses GOOGLE_API_KEY env var.
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY environment variable not set")
        
        self.client = genai.Client(api_key=self.api_key)
        self.vision_model = "gemini-2.0-flash"  # Latest Gemini model with vision
        self.text_model = "gemini-2.0-flash"
    
    def analyze_image(self, image: Image, prompt: str) -> str:
        """
        Analyze an image with a given prompt using Gemini vision.
        
        Args:
            image (PIL.Image): The image to analyze
            prompt (str): The prompt/question about the image
            
        Returns:
            str: Gemini's response about the image
        """
        try:
            if not prompt:
                prompt = "Describe this image in detail"
            
            response = self.client.models.generate_content(
                model=self.vision_model,
                contents=[prompt, image]
            )
            return response.text
        except Exception as e:
            return f"Error analyzing image: {str(e)}"
    
    def analyze_image_only(self, image: Image) -> str:
        """
        Analyze an image without a specific prompt.
        
        Args:
            image (PIL.Image): The image to analyze
            
        Returns:
            str: Gemini's detailed description of the image
        """
        return self.analyze_image(image, "Provide a detailed and comprehensive description of this image")
    
    def chat(self, message: str) -> str:
        """
        Send a text message to Gemini for a response (like ChatGPT).
        
        Args:
            message (str): The message to send
            
        Returns:
            str: Gemini's response
        """
        try:
            response = self.client.models.generate_content(
                model=self.text_model,
                contents=message
            )
            return response.text
        except Exception as e:
            return f"Error processing message: {str(e)}"
    
    def image_and_text_analysis(self, image: Image, text_context: str, question: str) -> str:
        """
        Combine image analysis with text context for more sophisticated queries.
        
        Args:
            image (PIL.Image): The image to analyze
            text_context (str): Additional text context
            question (str): The question to ask
            
        Returns:
            str: Gemini's combined response
        """
        try:
            combined_prompt = f"Context: {text_context}\n\nQuestion: {question}"
            response = self.client.models.generate_content(
                model=self.vision_model,
                contents=[combined_prompt, image]
            )
            return response.text
        except Exception as e:
            return f"Error with combined analysis: {str(e)}"
