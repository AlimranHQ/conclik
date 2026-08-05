from abc import ABC, abstractmethod


class KnowledgeProvider(ABC):

    @abstractmethod
    def get_knowledge(self, query):

        pass
