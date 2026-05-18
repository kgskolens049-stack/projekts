import requests
url="https://restcountries.com/v3.1/name/"
valsts=input("Ievadi valsti: ")
url+=valsts
atbilde=requests.get(url).json()[0]
print(f"{valsts}: galvaspilsēta ir {atbilde['capital'][0]}, reģions: {atbilde['region']}, iedzīvotāju skaits {atbilde['population']}")