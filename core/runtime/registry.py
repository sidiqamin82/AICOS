class ServiceRegistry:

    def __init__(self):

        self._services = {}

    def register(self, name, service):

        self._services[name.lower()] = service

    def get(self, name):

        return self._services.get(name.lower())

    def has(self, name):

        return name.lower() in self._services

    def list(self):

        return list(self._services.keys())