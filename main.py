import pandas as pd

izvjestaj = pd.read_csv("policijski_izvjestaj.csv")
osumnjiceni = pd.read_csv("osumnjiceni.csv")
kartice = pd.read_csv("pristupne_kartice.csv")
svjedoci = pd.read_csv("izjave_svjedoka.csv")
telefoni = pd.read_csv("telefonski_zapisi.csv")
finansije = pd.read_csv("finansijski_zapisi.csv")

print(f"Osumnjičenih: {len(osumnjiceni)}")
print(f"Pristupnih zapisa: {len(kartice)}")
print(f"Telefonskih zapisa: {len(telefoni)}")
print(f"Finansijskih zapisa: {len(finansije)}")

#KORAK 1

ubistvo = izvjestaj[izvjestaj["tip"] == "ubistvo"]
print(ubistvo[["datum","vrijeme","lokacija","opis"]].to_string(index=False))

#KORAK 2A

tech_hub_15 = kartice[(kartice["zgrada"]=="Tech Hub") & (kartice["datum"]=="2026-03-15")]

u_zgradi = tech_hub_15.merge(osumnjiceni,on="ime_prezime")

print(F"Ukupno ulazaka: {len(tech_hub_15)}")
print(f"Od toga osumnjicenih: {len(u_zgradi)}")
print(u_zgradi[["ime_prezime","vrijeme_ulaza","vrijeme_izlaza","veza_sa_zrtvom"]].to_string(index=False))

#KORAK 2B

tech_hub_sve = kartice[kartice["zgrada"]=="Tech Hub"]
sve = tech_hub_sve.merge(osumnjiceni,on="ime_prezime")
print(sve.groupby("ime_prezime")["datum"].nunique().sort_values(ascending=False).to_string())

print(u_zgradi["ime_prezime"].value_counts().to_string())

