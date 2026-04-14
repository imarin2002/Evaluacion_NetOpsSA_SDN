import json
import time

with open("/home/devasc/labs/devnet-src/parsing/myfile.json") as config_files:
    parsed_config = json.load(config_files)

print(type(parsed_config))

token = parsed_config["access_token"]
expira = parsed_config["expires_in"]

tiempo = int(time.time())

segundos = tiempo - expira

print("Token:", token)
print("Segundos restantes:", segundos)