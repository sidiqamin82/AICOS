class Condition:

    def __init__(self, func):

        self.func = func

    def evaluate(self, context):

        return bool(self.func(context))
