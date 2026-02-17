class ResponseStrategy:
    def respond(self, message):
        raise NotImplementedError

class FriendlyStrategy(ResponseStrategy):
    def respond(self, message):
        return "Hi! " + message

class FormalStrategy(ResponseStrategy):
    def respond(self, message):
        return "Good day. " + message

class ChatHandler:
    def handle(self, strategy: ResponseStrategy, message):
        return strategy.respond(message)
