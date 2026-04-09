import json

json_file = open('myfile.json', 'r')
ourjson = json.load(json_file)
print("El token es:", ourjson["token"])
print("Tiempo antes de que caduque el token:", ourjson["expiresIn"])
json_file.close()
