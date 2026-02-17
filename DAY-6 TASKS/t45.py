class Plugin:
    def execute(self):
        raise NotImplementedError

class CoreEngine:
    def __init__(self):
        self.plugins = []

    def register(self, plugin: Plugin):
        self.plugins.append(plugin)

    def run(self):
        for plugin in self.plugins:
            plugin.execute()
