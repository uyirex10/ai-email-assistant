class RuleBasedClassifier:
    def __init__(self):
        """
        Define keyword rules for classification.
        """
        self.rules = {
            "urgent": ["urgent", "asap", "immediately", "important"],
            "spam": ["win money", "lottery", "free offer", "click here"],
            "newsletter": ["unsubscribe", "newsletter", "weekly update"],
        }

    def classify(self, email_content: str):
        """
        Classify email using keyword matching.

        Returns:
        {
            "category": str,
            "confidence": float
        }
        """
        email = email_content.lower()

        for category, keywords in self.rules.items():
            for keyword in keywords:
                if keyword in email:
                    return {
                        "category": category,
                        "confidence": 0.9  # high confidence
                    }

        # fallback
        return {
            "category": "personal",
            "confidence": 0.5
        }