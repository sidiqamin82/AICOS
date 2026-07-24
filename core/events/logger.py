class EventLogger:

    def __call__(

        self,

        event

    ):

        print(

            f"[EVENT] {event.name}",

            event.payload

        )

