class EvaluationScheme:
    def evaluate(self, marks):
        raise NotImplementedError

class PercentageScheme(EvaluationScheme):
    def evaluate(self, marks):
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        return "C"

class PassFailScheme(EvaluationScheme):
    def evaluate(self, marks):
        return "Pass" if marks >= 50 else "Fail"

class EvaluationEngine:
    def process(self, scheme: EvaluationScheme, marks):
        return scheme.evaluate(marks)
