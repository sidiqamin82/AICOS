class ContextBuilder:

    def build(self, **kwargs):

        context = {}

        for key, value in kwargs.items():

            context[key] = value

        return context