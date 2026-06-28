#!/usr/bin/env python3

import libvirt
import sys
import string
import random
import requests
import os
import json

from xml.etree import ElementTree as ET

# Open config file
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

# Connect to VM
conn = libvirt.open(None)
if conn == None:
    print ('Failed to open connection to the hypervisor')
    sys.exit(1)

try:
    dom0 = conn.lookupByName(config['name'])
    #destroy vm if running
    dom0.destroy()

except:
    print ('Failed to find the main domain')
    sys.exit(1)

#revert to snapshot
#snap = dom0.snapshotLookupByName('v.0.1',0)
#dom0.revertToSnapshot(snap)
#os.system("cp /var/lib/libvirt/images/olive_swap.qcow2_ /var/lib/libvirt/images/olive_swap.qcow2")

#generate password
s = "abcdefghijklmnopqrstuvwxyz01234567890ABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()?"
k = random.randint(1, 9)
passlen = 8+k
#p =  "".join(random.sample(s,passlen ))
p=""
c=0
while c<passlen:
    p=p+"".join(random.sample(s,1))
    c=c+1

#update password
xml = dom0.XMLDesc(1)
root = ET.fromstring(xml)

graphics = root.find('./devices/graphics')
passwd = graphics.set('passwd',p)

newxml=ET.tostring(graphics)
# Debug
#print (newxml)

dom0.updateDeviceFlags(newxml.decode())

#start vm
if dom0.create()< 0:
    print('Can not boot guest domain.')

flag = dom0.isActive()
if flag == True:
    print('The domain is active.')
else:
    print('The domain is not active.')

#upload passwort to site
response = requests.post(config['syncurl']['reservation'], data={'secret': p})
#print response.text
#print (response.status_code)

#print "Domain 0: id %d running %s" % (dom0.ID(), dom0.OSType())
#print dom0.info()
