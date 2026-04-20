import json
from app.ai.client import ClaudeClient


class Summarizer:
    def __init__(self):
        self.client = ClaudeClient()

    def build_prompt(self, email_content: str) -> str:
        """
        Build prompt for summarization.
        """

        return f"""
You are an AI assistant.

Summarize the email below in 1-2 sentences.

Rules:
- Keep it short
- Capture key points only
- Do not add extra information

Return ONLY this JSON:
{{
  "summary": ""
}}

Email:
{email_content}
"""

    def summarize(self, email_content: str):
        """
        Generate summary using AI.
        """

        try:
            prompt = self.build_prompt(email_content)

            response = self.client.send_request(prompt)

            content = response.get("content", [{}])[0].get("text", "")

            result = json.loads(content)

            return result

        except Exception:
            return {
                "summary": "Unable to generate summary."
            }