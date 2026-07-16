from core.context.builder import ContextBuilder


class ContextEngine:

    def __init__(self, runtime):

        self.runtime = runtime

        self.builder = ContextBuilder(runtime)

    def build(self, **kwargs):

        return self.builder.build(**kwargs)