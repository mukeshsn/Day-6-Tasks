class Report:
    def generate(self):
        raise NotImplementedError

class SalesReport(Report):
    def generate(self):
        print("Generating Sales Report")

class InventoryReport(Report):
    def generate(self):
        print("Generating Inventory Report")

class ReportEngine:
    def run(self, report: Report):
        report.generate()
