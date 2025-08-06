# Create a base class Plugin with a method execute().
# Create subclasses like PrintPlugin, SavePlugin, EmailPlugin, each overriding execute().

class Plugin():
    def execute(self):
        print('Plugin Main')

class PrintPlugin(Plugin):
    def execute(self):
        print('Printing Plugin')

class SavePlugin(Plugin):
    def execute(self):
        print('Saving Plugin')

class EmailPlugin(Plugin):
    def execute(self):
        print('Emailing Plugin')