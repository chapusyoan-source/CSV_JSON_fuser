import csv
import json

def id_parcelle(ref, prefixe="000"):
    insee, section, numero = ref.split()
    return f"{insee}{prefixe.zfill(3)}{section.zfill(2)}{numero.zfill(4)}"

def fuser(f1,f2):
  with open(f1, newline="", encoding="utf-8") as f_csv:
    reader_f1 = list(csv.DictReader(f_csv, delimiter = ';'))
    for row in range(len(reader_f1)):
      reader_f1[row]["Bg Emplacement"] = id_parcelle(reader_f1[row]["Bg Emplacement"])
  with open(f2,newline="",encoding ="utf-8" ) as f_json:
    reader_f2 =json.load(f_json)
    print(reader_f2)
    index = {idx["id"]: idx for idx in reader_f2['features']}
    innerjoin = [rf1 | index[rf1["Bg Emplacement"]] for rf1 in reader_f1  if rf1["Bg Emplacement"] in index]    
  return innerjoin 

#print(reader_f1[1]["Bg Emplacement"]) 
#print(reader_f1)
fuser("Export_Parcelles_par_adresse_SaintCierge.csv","cadastre-07221-parcelles.json")    