class PriorityEngine:
    def __init__(self):
        """
        Define priority weights.
        """
        self.weights = {
            "urgent": 90,
            "personal": 60,
            "newsletter": 30,
            "spam": 10
        }

    def calculate_priority(self, email_content: str, category: str):
        """
        Calculate priority score based on category and keywords.
        """

        score = self.weights.get(category, 50)

        email = email_content.lower()

        # Boost score for urgency keywords
        if "asap" in email or "immediately" in email:
            score += 10

        # Reduce score for spam-like patterns
        if "unsubscribe" in email:
            score -= 10

        # Clamp between 0–100
        score = max(0, min(score, 100))

        return {
            "score": score,
            "level": self.get_priority_level(score)
        }

    def get_priority_level(self, score: int):
        """
        Convert score to level.
        """
        if score >= 80:
            return "high"
        elif score >= 50:
            return "medium"
        else:
            return "low"