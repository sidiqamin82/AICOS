class Confidence:

    def __init__(self):

        self.score = 0

    def update(self, score):

        self.score = score

    def ok(self):

        return self.score >= 80