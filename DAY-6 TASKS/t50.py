class Processor:
    def process(self, data):
        raise NotImplementedError

class TextProcessor(Processor):
    def process(self, data):
        return data.upper()

class NumberProcessor(Processor):
    def process(self, data):
        return [x * 2 for x in data]

class ProcessingEngine:
    def execute(self, processor: Processor, data):
        return processor.process(data)
