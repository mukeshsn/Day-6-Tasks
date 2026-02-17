class Model:
    def predict(self, data):
        raise NotImplementedError

class LinearModel(Model):
    def predict(self, data):
        return sum(data)

class TreeModel(Model):
    def predict(self, data):
        return max(data)

def run_prediction(model: Model, data):
    print(model.predict(data))
