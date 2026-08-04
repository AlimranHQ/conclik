from app.core.ai_services.ai_provider_manager import AIProviderManager
from app.core.ai_services.model_router import ModelRouter
from app.core.ai_services.prompt_manager import PromptManager
from app.core.ai_services.response_processor import ResponseProcessor


class AICoordinator:
    def __init__(self):
        self.provider_manager = AIProviderManager()
        self.model_router = ModelRouter()
        self.prompt_manager = PromptManager()
        self.response_processor = ResponseProcessor()

    def register_provider(self, name, config):
        self.provider_manager.register_provider(
            name,
            config
        )

    def register_model(self, name, config):
        self.model_router.register_model(
            name,
            config
        )

    def create_prompt(self, name, template, metadata=None):
        self.prompt_manager.create_prompt(
            name,
            template,
            metadata
        )

    def process_response(self, response, metadata=None):
        return self.response_processor.process(
            response,
            metadata
        )

    def status(self):
        return {
            "providers": self.provider_manager.status(),
            "models": self.model_router.status(),
            "prompts": self.prompt_manager.status(),
            "responses": self.response_processor.status(),
        }
