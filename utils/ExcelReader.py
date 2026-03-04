from openpyxl import load_workbook

class ExcelUtils:

    def __init__(self, file_path):
        self.file_path = file_path
        self.wb = load_workbook(file_path)
        self.sheet = self.wb.active

    def get_row_count(self):
        return self.sheet.max_row

    def read_data(self, row, col):
        return self.sheet.cell(row=row, column=col).value

    def write_data(self, row, col, value):
        self.sheet.cell(row=row, column=col).value = value
        self.wb.save(self.file_path)