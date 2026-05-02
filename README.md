# YAML & JSON Network Device Reader

A Python script that reads network device information from both YAML and JSON files and prints a clean summary.

## What it does
- Reads device data from YAML and JSON files
- Prints hostname, IP, type and location for each device
- Counts devices by type (router, switch, firewall)
- Demonstrates that both formats produce identical Python dictionaries

## How to run

Install the required library:
```
pip install pyyaml
```

Run the script:
```
python reader.py
```

## Sample output
![Output](screenshot.png)

```
--- Devices from YAML ---
Hostname : Router1
IP       : 192.168.1.1
Type     : router
Location : Mumbai

--- Summary from YAML ---
router   : 1
switch   : 1
firewall : 1

--- Devices from JSON ---
Hostname : Router1
IP       : 192.168.1.1
Type     : router
Location : Mumbai

--- Summary from JSON ---
router   : 1
switch   : 1
firewall : 1
```

## Files
- `reader.py` — main script
- `devices.yaml` — device data in YAML format
- `devices.json` — device data in JSON format

## Concepts used
- Reading YAML files with `pyyaml`
- Reading JSON files with Python's built-in `json` module
- Dictionary operations for counting
- Same function handling multiple data formats