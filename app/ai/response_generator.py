import json
from app.ai.client import ClaudeClient
from app.utils.logger import setup_logger

logger = setup_logger()


class ResponseGenerator:
    def __init__(self):
        self.client = ClaudeClient()

    def build_prompt(self, email_content: str, category: str) -> str:
        return f"""
You are an AI email assistant.

Generate a professional and concise reply to the email below.

Rules:
- Keep it short and clear
- Be polite and professional
- Match tone based on category
- Do NOT include unnecessary explanations

Category: {category}

Return ONLY this JSON:
{{
  "response": ""
}}

Email:
{email_content}
"""

    def generate(self, email_content: str, category: str):
        prompt = self.build_prompt(email_content, category)

        try:
            response = self.client.send_request(prompt)

            content = ""

            if isinstance(response, dict):
                if "content" in response:
                    content = response["content"][0].get("text", "")
                elif "completion" in response:
                    content = response["completion"]

            try:
                result = json.loads(content)
                return result
            except json.JSONDecodeError:
                logger.warning("JSON parsing failed, using raw response")

                return {
                    "response": content.strip() or "AI returned empty response"
                }

        except Exception as e:
            logger.error(f"[AI RESPONSE ERROR]: {e}")

            return {
                "response": "Temporary issue, will respond later."
            }