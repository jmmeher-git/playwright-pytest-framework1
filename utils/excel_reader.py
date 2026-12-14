import openpyxl

def get_excel_data(file_path: str, sheet_name: str = "Sheet1"):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]

    headers = next(sheet.iter_rows(min_row=1, max_row=1, values_only=True))
    #(username, password, expected)
    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        if any(row):
            data.append(dict(zip(headers, row)))
            print(data)

    return data