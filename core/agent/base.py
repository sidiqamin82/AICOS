from abc import ABC, abstractmethod


class BaseAgent(ABC):

    def __init__(
        self,
        runtime=None,
        broker=None
    ):
        self.runtime = runtime
        self.broker = broker
        self.workspace = runtime.workspace if runtime else None
        self.request = (
            runtime.request
            if runtime is not None
            else None
        )
        self.swarm = (
            runtime.swarm
            if runtime is not None
            else None
        )

    @property
    @abstractmethod
    def name(self):
        pass

    @property
    def description(self):
        return ""

    @abstractmethod
    def run(self, task):
        pass

    def delegate(self, agent, task):
        return self.runtime.orchestrator.delegate(
            agent,
            task
        )

    def emit(
        self,
        event_type,
        **payload,
    ):
        from core.events import Event

        if not hasattr(
            self.runtime,
            "events",
        ):
            return

        self.runtime.events.publish(
            Event(
                type=event_type,
                payload=payload,
                source=self.name,
            )
        )

    def send(self, receiver, content):
        if self.broker is None:
            raise RuntimeError(
                "Broker not attached."
            )
        self.broker.send(
            self.name,
            receiver,
            content
        )

    def receive(self):
        if self.broker is None:
            raise RuntimeError(
                "Broker not attached."
            )
        return self.broker.receive(
            self.name
        )
