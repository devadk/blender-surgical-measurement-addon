import csv
import glob

def readallcsv(pathlist):
    read_result = []
    for csvfile in pathlist:
        print(csvfile)
        with open(csvfile, newline='') as fo:
            reader = csv.reader(fo, dialect='excel')
            next(reader)
            resultline = next(reader)
            casenumber = str(csvfile[34:-14])
            resultline.insert(0,casenumber)
            #print(resultline[0]+";"+resultline[1])
            read_result.append(resultline[0]+";"+resultline[1])
            fo.close()
    return read_result
table = "_quaternion_rotation"
result_filename = "ergebnis_quaternion_rotation"
csvpaths = glob.glob("./Tabellenauswertung/*"+table+".csv")
print(csvpaths)
result = readallcsv(csvpaths)
print()
print("FULL RESULT")
print(result)


with open(result_filename+'.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile,delimiter=' ',quotechar='|', quoting=csv.QUOTE_MINIMAL)
    fieldnames = ["Fallnummer;W-Achse;X-Achse;Y-Achse;Z-Achse"]
    writer.writerow(fieldnames)
    for row in result:
        writer.writerow([row])
    
    print("finished writing csvfile")
    csvfile.close()

'''
import csv
>>> with open('eggs.csv', newline='') as csvfile:
...     spamreader = csv.reader(csvfile, delimiter=' ', quotechar='|')

list_variable_of_csv = []
for csv in patharg do:
    append(list_variable_of_csv)
csv_result_object = []
for list_variable_of_csv do:
    open csv in read
    skip first line
    append filename + second line as list into csv_result_object
    print list_variable_of_csv

write csv_result_object to new csv with headers


'''