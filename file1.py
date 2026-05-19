from openpyxl import Workbook


wb = Workbook()


ws = wb.active


ws['B1'] = "Name"
ws['B2'] = "Ayush"
ws['B3'] = "Rahul"
ws['B4'] = "Naina"


wb.save("data.xlsx")

print("Data saved successfully in Excel file!")