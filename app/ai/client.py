import os
import json
import requests
from dotenv import load_dotenv
from config import TIMEOUT, ENABLE_AI
from app.utils.logger import setup_logger

load_dotenv()
logger = setup_logger()


class ClaudeClient:
    def __init__(self):
        self.api_key = os.getenv("CLAUDE_API_KEY")
        self.base_url = "https://api.anthropic.com/v1/messages"
        self.mode = "real" if self.api_key and ENABLE_AI else "mock"

    def send_request(self, prompt: str):
        if self.mode == "mock":
            logger.info("Using MOCK AI")
            return self.mock_response(prompt)

        return self.real_request(prompt)

    def real_request(self, prompt: str):
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }

        data = {
            "model": "claude-3-haiku-20240307",
            "max_tokens": 300,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        try:
            response = requests.post(
                self.base_url,
                headers=headers,
                json=data,
                timeout=TIMEOUT
            )

            logger.info("Real API call successful")
            return response.json()

        except Exception as e:
            logger.error(f"[REAL API ERROR]: {e}")
            return self.mock_response(prompt)

    def mock_response(self, prompt: str):
        if "Summarize" in prompt:
            return {
                "content": [{
                    "text": json.dumps({
                        "summary": "This email discusses a request or update requiring attention."
                    })
                }]
            }

        if "Generate a professional and concise reply" in prompt:
            return {
                "content": [{
                    "text": json.dumps({
                        "response": "Thanks for your email. I will review and get back to you shortly."
                    })
                }]
            }

        return {
            "content": [{
                "text": json.dumps({
                    "response": "Mock response generated."
                })
            }]
        }