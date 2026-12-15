import polars as pl
import duckdb

listeVilles = ["N'djamena", 'Le Caire', 'Le Cap', 'Nairobi', 'Dakar', 'Alger', 'Los Angeles', 'New York', 'Ottawa', 'Austin', 'Anchorage', 'Lima', 'Rio', 'Ushuaia', 'Asuncion', 'Bangalore', 'Delhi', 'Tokyo', 'Bangkok', 'Séoul', 'Pékin', 'Singapour', 'Hong kong', 'Jakarta', 'Budapest', 'Lisbonne', 'Londres', 'Moscou', 'Paris', 'Téhérent', 'Dubaï', 'Sydney', 'Perth','Kinshasa','Kampala']
dicoAeroVille = {'RUA': "Kampala",'FIH' : "Kinshasa",'FKI',"Kinshasa",'GIG' : "Rio",'NDJ': "N'djamena", 'CAI': 'Le Caire', 'CPT': 'Le Cap', 'NBO': 'Nairobi', 'DKR': 'Dakar', 'ALG': 'Alger', 'LAX': 'Los Angeles', 'JFK': 'New York', ' LGA': 'New York', 'YOW': 'Ottawa', 'AUS': 'Austin', ' GRB': 'Austin', 'ANC': 'Anchorage', 'LIM': 'Lima', 'RBR': 'Rio', 'RIG': 'Rio', 'SDU': 'Rio', 'SCL': 'Ushuaia', 'ASU': 'Asuncion', 'BLR': 'Bangalore', 'DEL': 'Delhi', 'HND': 'Tokyo', 'NRT': 'Tokyo', 'DMK': 'Bangkok', 'BKK': 'Bangkok', 'GMP': 'Séoul', 'ICN': 'Séoul', 'NAY': 'Pékin', 'PEK': 'Pékin', 'SIN': 'Singapour', 'HKG': 'Hong kong', 'CGK': 'Jakarta', 'BUD': 'Budapest', 'LIS': 'Lisbonne', 'LCY': 'Londres', ' LGW': 'Londres', 'LHR': 'Londres', 'LTN': 'Londres', ' STN': 'Londres', 'SVO': 'Moscou', 'VKO': 'Moscou', ' DME': 'Moscou', 'ORY': 'Paris', ' BVA': 'Paris', 'CDG': 'Paris', 'IKA': 'Téhérent', 'DXB': 'Dubaï', 'SYD': 'Sydney', 'PER': 'Perth'}
listeAeroports = ['NDJ','CAI','CPT','NBO','DKR','ALG','LAX','JFK',' LGA','YOW','AUS',' GRB','ANC','LIM','RBR','RIG','SDU','SCL','ASU','BLR','DEL','HND','NRT','DMK','BKK','GMP','ICN','NAY','PEK','SIN','HKG','CGK','BUD','LIS','LCY',' LGW','LHR','LTN',' STN','SVO','VKO',' DME','ORY',' BVA','CDG','IKA','DXB','SYD','PER','GIG','RUA','FIH','FKI']
listeMois = ['Jan','Feb','March','Apr','May','June','Jul','Aug','Sept','Oct','Nov','Dec']
dico = {}
for mois in listeMois:
    donneeM=[]
    # Lire Excel
    df = pl.read_excel("C:\\Users\\sofiatemimevoisin\\OneDrive - Région Île-de-France\\NSI\\terminale\\maladieTrophés\\maladieTrophesNSI\\Data_airline_passengers_2010.xlsx",sheet_name=mois)

    # Convertir en Parquet
    df.write_parquet("data.parquet")

    # Interroger avec DuckDB
    con = duckdb.connect()
    for aeroport in listeAeroports:
        resultat = con.execute("""
            SELECT Destination,Prediction
            FROM 'data.parquet'
            WHERE Origin in ? AND Destination in ?
            """, [aeroport,listeAeroports]).fetchall()
        donneeM.append([aeroport,resultat])
    #print(donneeM)

    if mois =='Jan':
        for aero in donneeM:#aero = [origine, liste de desti]
            origineV = dicoAeroVille[aero[0]]
            dico[origineV] = {}
    for aero in donneeM: #renvoie liste [origine, liste de desti]
        origineA,listDes = aero
        origineV = dicoAeroVille[origineA]
        for desti in listDes: #revoie tuple (Aerodesti, nbpers)
            aeroDesti, nbpers = desti
            villeDesti = dicoAeroVille[aeroDesti]
            dicoV = dico[origineV]
            if villeDesti in dicoV:
                dicoV[villeDesti] += nbpers
            else:
                dicoV[villeDesti] = nbpers
          
#print(dico)

with open('flux.txt','w',encoding="utf-8") as fichier:
    for ville in listeVilles:
        desti = dico[ville]
        fichier.write(f"{ville} : {desti} \n")
