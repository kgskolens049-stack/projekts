'''
import requests
from datetime import datetime
url = "https://www.programmesana1.lv/api/vardaDienas"
vards = input("vārds: ")
datums = datetime.now().strftime("m-d")
url += "?vards=" + vards + "&datums=" + datums
atbilde = requests.get(url).json()
print(atbilde)
'''
'''
import requests
import json

url="https://programmesana2.lv/api/example/get"
vards=input("vārds: ")
uzvards=input("uzvārds: ")
url+="?"+"vards="+vards+"&uzvards="+uzvards

atbilde=requests.get(url).json()#vārdnīca
print(atbilde['sveiciens'])
'''
'''
#1.uzdevums
import requests
url="https://api.agify.io"
vards=input("vārds: ")
url+="?name="+ vards


atbilde=requests.get(url).json()
print(f"Vārds {atbilde['name']} ir sastopams {atbilde['count']}, aptuvenais vecums {atbilde['age']} ")
'''
'''
#2.uzdevums
import requests
url="https://api.genderize.io/"
vards=input("vārds: ")
url+="?name="+vards
print(url)

atbilde=requests.get(url).json()
print(atbilde['gender'])
'''
'''
#3.a uzdevums
import requests
url = "https://www.programmesana1.lv/api/vardaDienas"
vards = input("vārds: ")
url += "?vards="
atbilde = requests.get(url).json()
print(atbilde)

#3.b uzdevums
url="https://www.programmesana1.lv/api/vardaDienas"
dd=input("Diena: ")
mm=input("Mēnesis: ")
url+="?datums="+mm+"-"+dd
atbilde=requests.get(url).json()
print(atbilde['Vards'])
'''
'''
#4.uzdevums
import requests
url="https://api.genratr.com/"
garums=int(input("paroles garums: "))

url+="?length="+str(garums)+"&special&lowercase&uppercase&numbers"

atbilde=requests.get(url).json()['password']
print(atbilde)
datne=open('parole.txt',"w",encoding="utf-8")
datne.write(atbilde)
datne.close()
'''
'''
#5.uzdevums
import requests
url="https://restcountries.com/v3.1"
capital=input("capital: ")

url+="/capital/"+capital

atbilde=requests.get(url).json()[0]

print(atbilde)
'''