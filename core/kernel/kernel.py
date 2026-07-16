from core.kernel.queue import TaskQueue
from core.kernel.dispatcher import Dispatcher
from core.kernel.registry import Registry
from core.kernel.event_bus import EventBus
from core.kernel.task import Task


class Kernel:

    def __init__(self):

        self.queue = TaskQueue()

        self.registry = Registry()

        self.dispatcher = Dispatcher(self.registry)

        self.events = EventBus()

    def register(self, name, agent):

        self.registry.register(name, agent)

    def publish(self, task):

        self.queue.push(task)

    def publish_workflow(self, workflow, payload=None):

        for step in workflow.get_steps():

            task = Task(

                step["agent"],

                step["action"],

                payload

            )

            self.publish(task)

    def subscribe(self, event, callback):

        self.events.subscribe(event, callback)

    def emit(self, event, payload=None):

        self.events.emit(event, payload)

    def run(self):

        while not self.queue.empty():

            task = self.queue.pop()

            self.dispatcher.dispatch(task)