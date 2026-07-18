class SummaryMemory:

    def __init__(self):

        self.summary = ""

    def update(

        self,

        text

    ):

        self.summary = text

    def append(

        self,

        text

    ):

        if not self.summary:

            self.summary = text

        else:

            self.summary += "\n" + text

    def get(self):

        return self.summary

    def clear(self):

        self.summary = ""

    def empty(self):

        return self.summary == ""