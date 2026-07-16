class Context:

    def __init__(self):

        self.campaign = None

        self.objective = None

        self.tasks = []

        self.memory = None

        self.knowledge = None

        self.confidence = None

        self.metadata = {}

    def update(self, key, value):

        setattr(self, key, value)