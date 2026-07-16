from core.memory.working import WorkingMemory
from core.memory.project import ProjectMemory
from core.memory.knowledge import KnowledgeMemory
from core.memory.session import SessionMemory


class MemoryManager:

    def __init__(self):

        self.working = WorkingMemory()

        self.project = ProjectMemory()

        self.knowledge = KnowledgeMemory()

        self.session = SessionMemory()

    def inject(self, builder):

        return builder