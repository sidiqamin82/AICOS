import pkgutil
import importlib
import inspect


class AgentLoader:

    def load(self, kernel, runtime=None):

        package = importlib.import_module("agents")

        for _, name, ispkg in pkgutil.iter_modules(package.__path__):

            if not ispkg:
                continue

            spec = importlib.util.find_spec(f"agents.{name}.agent")

            if spec is None:
                continue

            module = importlib.import_module(f"agents.{name}.agent")

            for _, cls in inspect.getmembers(module, inspect.isclass):

                if cls.__module__ != module.__name__:
                    continue

                try:
                    agent = cls(runtime) if runtime is not None else cls()
                except TypeError:
                    agent = cls()

                kernel.register(
                    agent.name,
                    agent
                )

                print(f"[LOAD] {agent.name}")