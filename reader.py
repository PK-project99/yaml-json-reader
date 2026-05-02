import yaml
import json

def read_yaml(filename):
    with open(filename, 'r') as f:
        data = yaml.safe_load(f)
    return data
    
def read_json(filename):
    with open(filename, "r") as f:
        data = json.load(f)
    return data


def print_devices(data, source):
    print(f"\n\n\n\n--- Devices from {source} ---")

    for device in  data["devices"]:
        print(f"""
Hostname : {device['hostname']}
IP       : {device['ip_address']}
Type     : {device['type']}
Location : {device['location']}

   """)
        


def print_summary(data, source):

    devices_list={}
    for device in data["devices"]:
        if(device["type"] in devices_list):
            devices_list[device["type"]]+=1
        else:
            devices_list[device["type"]]=1
    
    print(f"--- Summary from {source} ---")
    for i in (devices_list):
        print(f"{i} : {devices_list[i]}")


        


yaml_data = read_yaml("devices.yaml")
print_devices(yaml_data, "YAML")
print_summary(yaml_data, "YAML")


json_data = read_json("devices.json")
print_devices(json_data,"JSON")
print_summary(json_data,"JSON")