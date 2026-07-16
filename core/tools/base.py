from abc import ABC, abstractmethod


class Tool(ABC):

    name = ""

    description = ""

    @abstractmethod
    def execute(self, **kwargs):

        raise NotImplementedError(
            "Tool must implement execute()."
        )