import csv

with open("inventory.csv") as inventoryFile:
	csvReader = csv.DictReader(inventoryFile)
	for serverRow in csvReader:
		print(serverRow["server_name"], serverRow["last_patched"])
