"""1.
jegyek = [2, 2, 4, 5, 5, 3]

atlag = sum(jegyek) / len(jegyek)
print(f"Eredeti átlag: {atlag}")

if atlag == 3.5:
    print("Szeretnél javítani a jobb jegyért? (igen/nem)")
    valasz = input().lower()
    
    if valasz == "igen":
        javitas = int(input("Mi a javítás eredménye? (1-5): "))
        jegyek.append(javitas)  
        uj_atlag = sum(jegyek) / len(jegyek)
        print(f"Új átlag javítás után: {uj_atlag}")
        print(f"Félév végi jegy: {round(uj_atlag)}")
    else:
        print("Nem javít, rosszabb jegyet kap: 3")
        print("Félév végi jegy: 3")
else:
    print(f"Félév végi jegy: {round(atlag)}")"""



"""2.
koltesek = [int(x) for x in ["1200", "1500", "0", "900", "1400", "3150", "0"]]
napok = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]

osszes_koltes = sum(koltesek)
napi_atlag = osszes_koltes / len(koltesek)
print(f"Napi átlagos költés: {napi_atlag:.0f} Ft")

felett_2000 = sum(1 for k in koltesek if k > 2000)
print(f"2000 Ft feletti költések száma: {felett_2000} alkalom")

max_ertek = max(koltesek)
max_nap_index = koltesek.index(max_ertek)
max_nap = napok[max_nap_index]
print(f"Legtöbbet {max_nap}n költötte: {max_ertek} Ft")

zsebpenz = int(input("Mennyi zsebpénzt kaptál a hét elején? "))
maradek = zsebpenz - osszes_koltes
if maradek > 0:
    print(f"Igen, maradt {maradek} Ft a következő hétre!")
else:
    print(f"Nem maradt pénz, {abs(maradek)} Ft hiányzik.")"""


"""3.
python
import random
import math

random.seed(42)  
homerek = [round(random.uniform(-20, 40)) for _ in range(12)]
honapok = ["január", "február", "március", "április", "május", "június",
           "július", "augusztus", "szeptember", "október", "november", "december"]

print("Havi átlaghőmérsékletek:", homerek)
print("Hónapok:", [h for h in honapok])

fagyos = sum(1 for h in homerek if h < 0)
print(f"Fagyos hónapok száma: {fagyos}")

ev_atlag = sum(homerek) / len(homerek)
print(f"Éves átlaghőmérséklet: {ev_atlag:.1f} °C")

max_homerseklet = max(homerek)
min_homerseklet = min(homerek)
max_honap_idx = homerek.index(max_homerseklet)
min_honap_idx = homerek.index(min_homerseklet)
print(f"Legmelegebb: {honapok[max_honap_idx]} ({max_homerseklet} °C)")
print(f"Leghidegebb: {honapok[min_honap_idx]} ({min_homerseklet} °C)")

harminc_felet = [h for h in homerek if h > 30]
if harminc_felet:
    print("Hőség volt ebben a hónapban!")
    for idx, h in enumerate(harminc_felet):
        honap_idx = homerek.index(h, idx * 10) 
        print(f" - {honapok[honap_idx]}: {h} °C")
else:
    print("Nem volt 30 °C feletti hónap.")"""