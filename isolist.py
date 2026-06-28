#!/usr/bin/env python3

import os
import requests
import json

# Open config file
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

# Scan directory
files=os.listdir(config['isodir'])

# Sort files
files.sort()

# Scan subdirectories
isos=[]
for f in files:
    if os.path.isdir(config['isodir']+f):
        files_=os.listdir(config['isodir']+f)
        files_.sort()
        for f_ in files_:
            isos.append(f+"/"+f_)
    else:
        isos.append(f)

# List images (debug)
#print (isos)

# Upload data
response = requests.post(config['syncurl']['isolist'], data={'files': json.dumps(isos)});
