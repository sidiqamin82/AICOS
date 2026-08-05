class Loop:

    def __init__(self, func):

        self.func = func

    def should_repeat(self, context):

        return bool(

            self.func(context)

        )
