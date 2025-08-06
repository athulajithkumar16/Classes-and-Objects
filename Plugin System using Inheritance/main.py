from plugin import Plugin, PrintPlugin, SavePlugin, EmailPlugin

class Manager():
    def __init__(self):
        self.plugins = []

    def load_plugins(self):
        plugin_classes = [PrintPlugin, SavePlugin, EmailPlugin]

        for i in plugin_classes:
            if issubclass(i, Plugin):
                self.plugins.append(i())

    def execute(self):
        for i in self.plugins:
            i.execute()

if __name__ == "__main__":
    manager = Manager()
    manager.load_plugins()
    manager.execute()