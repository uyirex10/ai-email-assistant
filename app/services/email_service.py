from app.caching.cache import Cache
from app.classification.rule_based import RuleBasedClassifier
from app.classification.ai_classifier import AIClassifier
from app.ai.response_generator import ResponseGenerator
from app.ai.summarizer import Summarizer
from app.services.priority_engine import PriorityEngine
from app.utils.logger import setup_logger
from config import MAX_SUMMARY_LENGTH

logger = setup_logger()


class EmailService:
    def __init__(self):
        self.cache = Cache()
        self.rule_classifier = RuleBasedClassifier()
        self.ai_classifier = AIClassifier()
        self.response_generator = ResponseGenerator()
        self.summarizer = Summarizer()
        self.priority_engine = PriorityEngine()

    def should_summarize(self, email_content):
        return len(email_content) > MAX_SUMMARY_LENGTH

    def should_generate_response(self, category):
        return category not in ["spam", "newsletter"]

    def process_email(self, email_content):

        logger.info("Processing new email")

        # 1. CACHE CHECK
        cached = self.cache.get(email_content)
        if cached:
            logger.info("Cache hit")
            return {"source": "cache", "result": cached}

        # 2. CLASSIFICATION
        rule = self.rule_classifier.classify(email_content)

        if rule["confidence"] >= 0.8:
            classification = rule
            source = "rule"
        else:
            classification = self.ai_classifier.classify(email_content)
            source = "ai"

        # 3. RESPONSE
        response_text = None
        response_source = None

        if self.should_generate_response(classification["category"]):
            cached_response = self.cache.get_response(email_content)

            if cached_response:
                response_text = cached_response
                response_source = "cache"
            else:
                response = self.response_generator.generate(
                    email_content,
                    classification["category"]
                )
                response_text = response["response"]
                response_source = "ai"
                self.cache.set_response(email_content, response_text)

        # 4. SUMMARY
        summary_text = None
        summary_source = None

        if self.should_summarize(email_content):
            cached_summary = self.cache.get_summary(email_content)

            if cached_summary:
                summary_text = cached_summary
                summary_source = "cache"
            else:
                summary = self.summarizer.summarize(email_content)
                summary_text = summary["summary"]
                summary_source = "ai"
                self.cache.set_summary(email_content, summary_text)

        # 5. PRIORITY
        priority = self.priority_engine.calculate_priority(
            email_content,
            classification["category"]
        )

        final = {
            "classification": classification,
            "response": response_text,
            "summary": summary_text,
            "priority": priority,
            "meta": {
                "classification_source": source,
                "response_source": response_source,
                "summary_source": summary_source
            }
        }

        # 6. STORE
        self.cache.set(email_content, final)

        return {"source": source, "result": final}