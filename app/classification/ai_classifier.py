import json
from app.ai.client import ClaudeClient

class AIClassifier:
    def __init__(self):
        self.client = ClaudeClient()

    def build_prompt(self, email_content: str) -> str:
        """
        Create structured prompt for consistent AI output.
        """
        return f"""
You are an email classification assistant.

Classify the email into one of these categories:
- urgent
- spam
- newsletter
- personal

Rules:
- Urgent = requires immediate action
- Spam = promotional or suspicious
- Newsletter = bulk updates
- Personal = human conversation

Return ONLY this JSON:
{{
  "category": "",
  "confidence": 0.0
}}

Email:
{email_content}
"""

    def classify(self, email_content: str):
        """
        Classify email using AI.
        """
        prompt = self.build_prompt(email_content)

        try:
            response = self.client.send_request(prompt)

            # Extract text (depends on API structure)
            content = response.get("content", [{}])[0].get("text", "")

            # Parse JSON
            result = json.loads(content)

            return result

        except Exception:
            # fallback if AI fails
            return {
                "category": "personal",
                "confidence": 0.3
            }