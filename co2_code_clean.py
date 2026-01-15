import pandas as pd
import numpy as np
import pyarrow

data = pd.read_parquet(r'C:\Users\alexd\Desktop\WorkSpace\NoteBook_Jupyter\Projet_DA_DST_Co2\co2_cars.parquet', engine= 'pyarrow')

data.columns.str.strip()

data = data[data["Type_Carburant"] != "unknown"]

cols_to_drop = ["Enedc (g/km)","W (mm)","At1 (mm)","At2 (mm)",
                "Ernedc (g/km)","De","Vf","Ct","Cr","r","MMS",
                "Mh","VFN","Tan","Ve","Status","RLFI","ech","Va",
                "T","Mp","Man","Fm","ec (cm3)","IT","Erwltp (g/km)",
                "year","Date of registration"]

cols_to_0 = ["z (Wh/km)",
             "Erwltp (g/km)",
             "Electric range (km)",
             "ec (cm3)",
             "Fuel consumption "]

rename_col = {"Man" : "Groupe",
              "Mk" : "Constructeur",
              "Cn" : "Model",
              "m (kg)" : "Poids(kg)",
              "Mt" : "WLTP_poids",
              "Ewltp (g/km)" : "Co2_Emission(WLTP)",
              "Ft" : "Type_Carburant",
              "ec (cm3)" : "Puissance_cm3",
              "ep (KW)" : "Puissance_KW",
              "z (Wh/km)" : "Conso_Wh/km",
              }



regles = [
    ("OPE",   "OPEL"),
    ("SSANG", "SSANGYONG"),
    ("TOYO",  "TOYOTA"),
    ("MER",   "MERCEDES-BENZ"),
    ("VOLK",  "VOLKSWAGEN"),
    ("LAMBO", "LAMBORGHINI"),
    ("POR",   "PORSCHE"),
    ("AUD",   "AUDI"),
    ("BMW",   "BMW"),
    ("CITRO", "CITROËN"),
    ("FIAT",  "FIAT"),
    ("PEUG",  "PEUGEOT"),
    ("FORD",  "FORD"),
    ("RENAU", "RENAULT"),
    ("GREAT", "GREAT WALL"),
]

data["Constructeur"] = data["Constructeur"].replace({"AUTOMOBILI LAMBORGHINI"        : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHINI S."     : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHINI S.P.A." : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHINI S.P.A"  : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHIN"         : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHINI SP"     : "LAMBORGHINI",
                                                     "AUTOMOBILI LAMBORGHINI SPA"    : "LAMBORGHINI",
                                                     "VOLSKWAGEN" : "VOLKSWAGEN",
                                                     "VW"         : "VOLKSWAGEN",
                                                     "CMS-AUTO/MERCEDES-BENZ" : "MERCEDES-BENZ",
                                                     "CMS AUTO/MERCEDES-BENZ" : "MERCEDES-BENZ",
                                                     "LANDROVER" : "LAND ROVER",
                                                     "NISSSAN" : "NISSAN",
                                                     "NISSA" : "NISSAN",
                                                     "ROLLS-ROYCE" : "ROLLS ROYCE",
                                                     "SSAYNGYONG" : "SSANGYONG",
                                                     "MC LAREN" : "MCLAREN",
                                                     "DFSK SERES SOKON"        : "DFSK MOTOR",
                                                     "DFSK SERES SOKON FENGON" : "DFSK MOTOR",
                                                     "DFSK SERES SOKON FENG"   : "DFSK MOTOR",
                                                     "DFSK"                    : "DFSK MOTOR",
                                                     "SERES"                   : "DFSK MOTOR",
                                                     "LYNK & CO"  : "LYNK&CO",
                                                     "LYNK AND CO" : "LYNK&CO",
                                                     "MITSUBISHI (J)" : "MITSUBISHI",
                                                     "CATERHAM CARS LTD." : "CATERHAM",
                                                     "ALLIED VEHICLES LTD." : "ALLIED VEHICLES LTD",
                                                     "CHERY JAECOO" : "CHERY",
                                                     "HYUNDAI GENESIS" : "HYUNDAI",
                                                     "INEOS GRENADIER" : "INEOS",
                                                     "KG MOBILITY" : "KGM",
                                                     "MG  ROEWE" : "MG",
                                                     "MG ROEWE"  : "MG",
                                                     "SOCIETE DES AUTOMOBILES ALPINE(SAA)" : "ALPINE"
                                                     })


constructeur_map = {
    "1103" : "SMART",
    "122"  : "VOLVO",
    "124"  : "VOLKSWAGEN",
    "15"   : "BMW",
    "166"  : "TOYOTA",
    "1683" : "SEAT",
    "17"   : "BENTLEY",
    "180"  : "PORSCHE",
    "189"  : "HONDA",
    "211"  : "AUDI",
    "162"  : "ALFA ROMEO",
    "170"  : "SUZUKI",
    "218"  : "LAMBORGHINI",
    "224"  : "MAZDA",
    "267"  : "JEEP",
    "27"   : "CITROËN",
    "350"  : "ROLLS ROYCE",
    "411"  : "NISSAN",
    "428"  : "FERRARI",
    "447"  : "SEAT",
    "45"   : "FIAT",
    "46"   : "FORD",
    "544"  : "MASERATI",
    "596"  : "DACIA",
    "66"   : "JAGUAR",
    "692"  : "HYUNDAI",
    "72"   : "LAND ROVER",
    "760"  : "KIA",
    "894"  : "SSANGYONG",
    "948"  : "LEXUS",
    "95"   : "PEUGEOT",
    "255"  : "LOTUS",
    "76"   : "MG",
    "79"   : "MORGAN",
    "93"   : "OPEL",
    "77"   : "MERCEDES-BENZ",
    "104"  : "RENAULT",
    "108"  : "SKODA",
    "1089" : "MINI",
    "77"   : "MERCEDES-BENZ",
    "104"  : "RENAULT",
    "108"  : "SKODA",
    "1089" : "MINI"
    }

country_map = {
    "NL" : "Netherlands",
    "SE" : "Sweden",
    "NO" : "Norway",
    "FR" : "France",
    "DE" : "Germany",
    "ES" : "Spain",
    "AT" : "Austria",
    "GR" : "Greece",
    "IS" : "Iceland",
    "EE" : "Estonia",
    "SI" : "Slovenia",
    "HU" : "Hungary",
    "DK" : "Denmark",
    "RO" : "Romania",
    "IT" : "Italy",
    "IE" : "Ireland",
    "CZ" : "Czech Republic",
    "FI" : "Finland",
    "LT" : "Lithuania",
    "LV" : "Latvia",
    "HR" : "Croatia",
    "LU" : "Luxembourg",
    "PT" : "Portugal",
    "PL" : "Poland",
    "CY" : "Cyprus",
    "BG" : "Bulgaria",
    "MT" : "Malta",
    "BE" : "Belgium",
    "SK" : "Slovakia"
}



def clean_constructeur(x):
    if pd.isna(x):
      return x
    
    x = str(x)
    
    for prefix, new_name in regles:
        if x.startswith(prefix):
            return new_name
    return x

data["Constructeur"] = data["Constructeur"].apply(clean_constructeur)

data = data.rename(columns = rename_col)

data[cols_to_0] = data[cols_to_0].fillna(0)

data = data.drop(columns = cols_to_drop)

data["Constructeur"] = data["Constructeur"].astype(str).replace(constructeur_map)

data["Pays"] = data["Country"].map(country_map)


data["Type_Carburant"] = data["Type_Carburant"].replace({"diesel/electric" : "Hybride Diesel",
                                                         "petrol/electric" : "Hybride Essence",
                                                         "diesel"          : "Diesel",
                                                         "petrol"          : "Essence",
                                                         "e85"             : "Essence",
                                                         "lpg"             : "Autre",
                                                         "hydrogen"        : "Autre",
                                                         "ng"              : "Autre",
                                                         "electric"        : "Electric"})


data['Etiquette_CO2'] = pd.cut(
    data['Co2_Emission(WLTP)'],
    bins=[-np.inf, 100, 120, 140, 160, 200, 250, np.inf],
    labels=['A', 'B', 'C', 'D', 'E', 'F', 'G']
)


q = data["WLTP_poids"].quantile([0.25, 0.5, 0.75])

q25 = q.loc[0.25]
q50 = q.loc[0.50]
q75 = q.loc[0.75]

def poids_quartile(x):
    if x <= q25:
        return "Q1_Léger"
    elif x <= q50:
        return "Q2_Moyen"
    elif x <= q75:
        return "Q3_Lourd"
    else:
        return "Q4_Très_lourd"

data["Poids_Quartile"] = data["WLTP_poids"].apply(poids_quartile)


q = data["Puissance_KW"].quantile([0.25, 0.5, 0.75])

q25 = q.loc[0.25]
q50 = q.loc[0.50]
q75 = q.loc[0.75]

def poids_quartile(x):
    if x <= q25:
        return "Q1_Faible"
    elif x <= q50:
        return "Q2_Moyen"
    elif x <= q75:
        return "Q3_Puissant"
    else:
        return "Q4_Très_Puissant"

data["PuissanceKW_Quartile"] = data["Puissance_KW"].apply(poids_quartile)

data = data.dropna(subset = ["Puissance_KW",
                             "WLTP_poids",
                             "Model",
                             "Co2_Emission(WLTP)",
                             "Etiquette_CO2"])


def remove_outliers_iqr_multi(df, columns):
    for col in columns:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
    return df

data = remove_outliers_iqr_multi(data, ["Puissance_KW", "WLTP_poids"])


data = data[~(data["Type_Carburant"].isin(["Essence","Diesel"]) 
             & (data["Fuel consumption"] == 0.0))]

data = data[~(data["Type_Carburant"].isin(["Electric","Hybribe Diesel","Hybride Essence"]) 
             & (data["Electric range (km)"] == 0.0))]

data = data[~(data["Type_Carburant"].isin(["Electric","Hybribe Diesel","Hybride Essence"]) 
             & (data["Conso_Wh/km"] == 0.0))]

data = data[~(data["Type_Carburant"].isin(["Hybribe Diesel","Hybride Essence"]) 
             & (data["Fuel consumption"] == 0.0))]

sample = data.sample(n = 900000, random_state=42)