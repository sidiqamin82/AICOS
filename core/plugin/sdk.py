"""
H21D + H21E + H21F — Plugin SDK

Public API for plugin developers.

Usage:
    from aicos import Agent, Tool, subscribe

    class WeatherAgent(Agent):
        name = "Weather"
        def run(self, task):
            return "Weather data"

    class WeatherTool(Tool):
        name = "weather"
        def execute(self, **kwargs):
            return {"temp": 25}

    class LoggerPlugin:
        @subscribe("task_completed")
        def on_finish(self, event):
            print(f"Task done: {event.payload}")
"""

from core.tools.base import Tool


class Agent:
    """
    Base class for agent plugins.

    Plugin authors just set `name = "AgentName"` as a class attribute
    and implement `run(self, task)`.
    """
    name = ""
    runtime = None
    broker = None

    def __init__(self, runtime=None, broker=None):
        self.runtime = runtime
        self.broker = broker

    def run(self, task):
        raise NotImplementedError("Agent plugins must implement run()")

    def delegate(self, agent, task):
        if self.runtime and hasattr(self.runtime, 'orchestrator'):
            return self.runtime.orchestrator.delegate(agent, task)
        raise RuntimeError("Runtime not available for delegation")

    def send(self, receiver, content):
        if self.broker is None:
            raise RuntimeError("Broker not attached.")
        self.broker.send(self.name, receiver, content)

    def receive(self):
        if self.broker is None:
            raise RuntimeError("Broker not attached.")
        return self.broker.receive(self.name)


# ── Event subscription decorator ──
def subscribe(*event_names):
    """
    Decorator that marks a method as an event subscriber.

    Usage:
        class MyPlugin:
            @subscribe("task_completed", "task_failed")
            def on_task_event(self, event):
                print(f"Event: {event.name}")
    """
    def decorator(func):
        if not hasattr(func, '_subscribed_events'):
            func._subscribed_events = []
        func._subscribed_events.extend(event_names)
        return func
    return decorator
