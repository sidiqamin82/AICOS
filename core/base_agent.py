from abc import ABC, abstractmethod


class BaseAgent(ABC):

    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.memory = []
        self.status = "IDLE"

    def log(self, message):
        print(f"[{self.name}] {message}")

    def remember(self, item):
        self.memory.append(item)

    @abstractmethod
    def execute(self, task):
        pass