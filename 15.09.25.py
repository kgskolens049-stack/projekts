'''
#15.09.25
print("teksts")
x=5.0
k='mainīgais'
m=float(input("ievadi"))
print(m)
a,b,c=input("ievadi").split()
'''
'''
#22.09.25
a=int(input("a= "))#skailtis
sk=1#skaitļu skaits
sum=0
while a!=0:
    sum+=a
    sk+=1
    a = int(input("a= "))
print(f"vid={sum/sk}") 
'''
'''
x=int(input("x= "))
if x>0:
    for i in range(x,0,-1):
        print(i)
else:
    print("kļūda")
'''
'''
#sk=skaitļi
saraksts=[int(sk)for sk in input("Ievadi skaitļus, atdalot tos ar atstarpi: ").split()]
for i in range(len(saraksts)-1):
    if saraksts[i]==saraksts[i+1]:
        print(saraksts[i],saraksts[i+1])
'''
'''
#29.09.25.py
try:
    saraksts=[int(sk) for sk in input("Ievadi skaitlus, atdalot tos ar atstarpi:").split()]
except ValueError:
    print("Kļūdaina vērtība")
for i in range (len(saraksts)-1):
    if saraksts [i] == saraksts[i+1]:
        print(saraksts[i],saraksts[i+1])
'''
'''
#06.10.2025-pārbaudes darbs
def aperekina_ienemumus(vazes):
    kopa=0
    rezultati=[]
    for v in vazes:
        try:
            svars=float(v["svars"])
            cena=float(v["cena_g"])
            if svars<=0 or cena <=0:
                raise ValueError("Svars un cena nevar būt negatīvi")
            ienemumi=svars*cena
            kopa+=ienemumi
            rezultati.append({"materiāls":v["materiāls"],"svars":svars,"cena_g":cena,"ieņēmumi":ienemumi})
        except (ValueError,TypeError) as e:
            print(f"Kļūda apstrādājot {v}:{e}")
    return rezultati, kopa

#Teksta dati
vazes=[{"materiāls": "PLA", "svars":50, "cena_g":0.05},
       {"materiāls": "PCL", "svars":0, "cena_g":0.07},
       {"materiāls": "PETG", "svars":200, "cena_g":0.10},
       {"materiāls": "PLA", "svars":-10, "cena_g":0.05},
       {"materiāls": "PCL", "svars":50, "cena_g":-0.07},
       {"materiāls": "PLA", "svars":"piecdesmit", "cena_g":0.05},]
rezultati, kopa=aperekina_ienemumus(vazes)
for r in rezultati:
    print(r)

print("Kopējie ieņēmumi: ",kopa) 
'''
'''
class skoleni:
    def __init__(self,vards,uzvards,epasts):
        self.vards=vards
        self.uzvards=uzvards
        self.epasts=epasts
    def info(self):
        print(self.vards,self.uzvards,self.epasts)

#objektu
Bluss=skoleni("Artūrs","Bluss","ArtursBluss@gmail.com")
Bluss.info()
'''
'''
#13.10.25
class persona:
    def __init__(self, vards, uzvards, klase,skola):#definēju konstruktoru
        self.vards=vards
        self.uzvards=uzvards
        self.klase=klase
        self.skola=skola

    def SkolaKlase(self):
        print(f"{self.vards} {self.uzvards} mācās {self.klase} {self.skola}")

#definēju objektu
arturs=persona("Artūrs","Bluss", "11a", "KVĢ")
arturs.SkolaKlase()
'''
'''
class kvardrats:
    def __init__(self, mala):
        self.mala=mala

    def P(self):
        print(f"P={4*self.mala}")
    def S(self):
        print(f"S={self.mala**2}")

#definēsim objektu

fig=kvardrats(5)
fig.P()#aprēķinu objekta fig P ar malu 5 cm
fig.S()
'''
'''
#27.10.25
class Taisnsturis:
    def __init__(self,mala1,mala2):
        self.mala1=mala1
        self.mala2=mala2

    def P(self):
        print(f"P={2*(self.mala1+self.mala2)}")
    def S(self):
        print(f"S={self.mala1+self.mala2}")

class Kvadrats:
    def __init__(self,mala1):
        self.mala1=mala1

    def P(self):
        print(f"P={4*self.mala1}")
    def S(self):
        print(f"S={self.mala1**2}")
class trijsturis:
    def __init__(self,mala1,mala2,mala3,h):
        self.mala1=mala1
        self.mala2=mala2
        self.mala3=mala3
        self.h=h

    def P(self):
        print(f"P={self.mala1+self.mala2+self.mala3}")
    def S(self):
        print(f"S={(self.mala1*self.h)/2}")

#veidoju objektu
mala1=int(input("a= "))
mala2=int(input("b= "))
ta1=Taisnsturis(mala1,mala2)
ta1.P()
ta1.S()
print(ta1.__class__)
print(ta1.mala2,ta1.mala1)

mala1=int(input("a= "))
mala2=int(input("b= "))
ta2=Taisnsturis(mala1,mala2)
ta2.P()
ta2.S()

#objekts kvadrats
kv1=Kvadrats(10)
kv1.P()
kv1.S()
print(kv1.__class__)

#trijstūris
tr1=trijsturis(11,5,6,8)
tr1.P()
tr1.S()
print(tr1.__class__)
'''
'''
class autors:
    def __init__(self,vards,uzvards,epasts,pseidonims):
        self.vards=vards
        self.uzvards=uzvards
        self.__epasts__=epasts
        self.pseidonims=pseidonims
    def GramataAutors(self):
        print(f"Grāmatas pseidonīms ir {self.pseidonims}")


class gramata:
    def __init__(self, nosaukums, izdevejs, izdosanas_gads, lpp_sk):
        self.nosaukums=nosaukums
        self.izdevejs=izdevejs
        self.__izdosanas_gads__=izdosanas_gads
        self.lpp_sk=lpp_sk
    def nosaukums_info(self):
        print(f"self.nosaukums")
    def gramata_info(self):
        print(self.nosaukums,self.izdevejs,self.izdosanas_gads,self.lpp_sk)

#obejkts
a1=autors("Sergejs", "Krumpāns", "zvaigznite@hotmail.com", "Čerkabes")
a1.GramataAutors()

#objekta gramata
g1=gramata("Gūtenmorgens", "Pētergailis", 2011, 1488)
g1.nosaukums_info()
'''
'''
class bankas_konts:
    def __init__(self,konta_nr,vards,uzvards,pers_kods,bilance):
        self.konta_nr=konta_nr
        self.__vards=vards
        self.__uzvards=uzvards
        self.__pers_kods=pers_kods
        self.__bilance=bilance

    def bilance_info(self):
        print(f"Jūsu bankas kontā ir {self.__bilance} eiro.")

    def iznemt(self,nauda):
        if self.__bilance>=nauda:
            self.__bilance-=nauda
            print(f"Jūs izņēmāt {nauda}, konta atlikums ir {self.__bilance} eiro.")
        else:
            print("Nepietiekoši līdzekļu!")

    def ieguldijums(self,nauda):
        self.__bilance+=nauda
        print(f"Kontā ir {self.__bilance}")

#objekti
konta_nr=input("Ievadi konta nr")
vards=input("Ievadi vārdu")
uzvards=input("Ievadi uzvārdu")
pk=input("Ievadi personas kodu")
konta_bilance=float(input("Ievadi konta bilanci"))
nauda=float(input("Ievadi naudas apjomu"))
konts1=bankas_konts(konta_nr,vards,uzvards,pk,konta_bilance)
konts1.bilance_info()
izvele=input("Izvēlies +(ieguldīt), -(izņemt)")
if izvele=="-":
    konts1.iznemt(nauda)
elif izvele=="+":
    konts1.ieguldijums(nauda)
else:
    print("Kļūda")

print(konts1._bankas_konts__bilance)
konta_nr=input("Ievadi konta nr")
vards=input("Ievadi vārdu")
uzvards=input("Ievadi uzvārdu")
pk=input("Ievadi personas kodu")
konta_bilance=float(input("Ievadi konta bilanci"))
nauda=float(input("Ievadi naudas apjomu"))
konts2=bankas_konts(konta_nr,vards,uzvards,pk,konta_bilance)
konts2.bilance_info()
izvele=input("Izvēlies +(ieguldīt), -(izņemt)")
if izvele=="-":
    konts2.iznemt(nauda)
elif izvele=="+":
    konts2.ieguldijums(nauda)
else:
    print("Kļūda")
'''
'''
class darbinieki:
    def __init__(self,id,vards,uzvards,likme,dienas,telefons,alga):
        self.id=id
        self.vards=vards
        self.uzvards=uzvards
        self.likme=likme
        self.dienas=dienas
        self.__telefons=telefons
        self.__alga=alga

    def aprekins(self):
        self.__alga=self.likme*self.dienas
        print(self.__alga)

class administrators(darbinieki):
    def __init__(self,id,vards,uzvards,likme,dienas,telefons,alga,piemaksa):
        super().__init__(id,vards,uzvards,likme,dienas,telefons,alga)
        self.__piemaksa=piemaksa

    def aprekins1(self):
        self.__alga=self.likme*self.dienas+self.__piemaksa
        print(self.__alga)

#objekts1
d1=darbinieki("id23", "Jānis", "Kļaviņš", 20, 30, "23526287", None)
d1.aprekins()
print(d1.vards, d1._darbinieki__alga)

#administrators
a1=administrators("id34", "Aina", "Eglīte", 25,23, "2356687495", None, 2356)
a1.aprekins()
a1.aprekins1()
print(a1.vards,a1._administrators__alga)
'''
'''
class Pokemoni:
    def __init__(self,vards,pokemona_veids,spejas,speks):
        self.vards=vards
        self.pokemona_veids=pokemona_veids
        self.spejas=spejas
        self.__speks=speks


class AtvasinatiePokemoni:
    def __init__(self,vards,pokemona_veids,spejas,speks,vecums):
        self.vards=vards
        self.pokemona_veids=pokemona_veids
        self.spejas=spejas
        self.__speks=speks
        self.vecums=vecums


#objekts
pikachu=Pokemoni("Pikachu","Elektrība", "ZibensBulta", 99)
charmander=AtvasinatiePokemoni("Charmander", "Uguns","EgunsElpla", 77, 5)
'''
'''
#01.12.25
class Doktorants:
    def __init__(self,nosaukums, pacientu_skaits):
        self.nosaukums=nosaukums
        self.pacientu_skaits=pacientu_skaits
    def izdrukat_datus(self):
        print(f"Doktorāts {self.nosaukums} apkalpo {self.pacientu_skaits} pacientus.")

    def saglabasana(self):
        datne = open("doktorants.txt", "w", encoding="utf-8")
        datne.write(f"Doktorāts {self.nosaukums} apkalpo {self.pacientu_skaits} pacientus.")
        datne.close()

#objekts
nosaukums=input("Ievadiet doktorāta nosaukumu: ")
pacientu_skaits=int(input("Ievadiet pacientu skait: "))
doktorants=Doktorants(nosaukums,pacientu_skaits)
doktorants.izdrukat_datus()
doktorants.saglabasana()

#Saglabāšana
#datne=open("doktorants.txt","w",encoding="utf-8")
#datne.write(str(doktorants.izdrukat_datus()))
#datne.close()
'''

