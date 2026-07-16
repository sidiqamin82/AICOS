class Workflow:

    def __init__(self, name):

        self.name = name

        self.tasks = []

    def add(self, task):

        self.tasks.append(task)

    def run(self):

        for task in self.tasks:

            print(task.name)