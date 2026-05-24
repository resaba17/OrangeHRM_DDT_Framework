from openpyxl import load_workbook

def getRowCount(file, sheetName):
    workbook = load_workbook(file)
    sheet = workbook[sheetName]
    return sheet.max_row

def readData(file, sheetName, rowNum, colNum):
    workbook = load_workbook(file)
    sheet = workbook[sheetName]
    return sheet.cell(row=rowNum, column=colNum).value

def writeData(file, sheetName, rowNum, colNum, data):
    workbook = load_workbook(file)
    sheet = workbook[sheetName]
    sheet.cell(row=rowNum, column=colNum).value = data
    workbook.save(file)