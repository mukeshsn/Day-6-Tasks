class Plugin:
    def execute(self):
        raise NotImplementedError

class CoreEngine:
    def run(self, plugin: Plugin):
        plugin.execute()
