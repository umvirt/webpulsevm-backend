#!/usr/bin/env python3

import libvirt
import sys
import string
import random
import requests
import json
import os

from xml.etree import ElementTree as ET
from pathlib import Path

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
    #dom0.destroy()

except:
    print ('Failed to find the main domain')
    sys.exit(1)

# Get request
request = requests.get(config['syncurl']['cmdrequest'])
text=request.text
j=json.loads(text)

# Debug
#print (json)

# Get command and it arguments
command=j['command']
arguments=j['arguments']
result=""

# Get VM XML data 
xml = dom0.XMLDesc(0)

if command=="release":
    script_dir = Path(__file__).resolve().parent
    os.system(str(script_dir) +'/restart.py')

if command=="stop" and dom0.isActive()==True:
    dom0.destroy()

if command=="start" and dom0.isActive()==False:
    result=dom0.create()

if command=="restart" and dom0.isActive()==True:
    dom0.destroy()
    result=dom0.create()

if command=="set_cd":
    image=arguments['image']
    root = ET.fromstring(xml)
    disk = root.find('./devices/disk')
    #print ET.tostring(disk)
    source=disk.find('source')
    disk_ = source.set('file',config['isodir']+image)
    newxml=ET.tostring(disk)
    #print newxml
    if dom0.isActive()==True:
        dom0.destroy()
    dom0.updateDeviceFlags(newxml.decode())
    result=dom0.create()

if command=="set_vga":
    vgamodel=arguments['model']
    print (vgamodel)
    root = ET.fromstring(xml)
#    devices=root.find('./devices')

    video = root.find('./devices/video')
#    #print ET.tostring(disk)
#    model=video.find('model')
#    model_ = model.set('type',vgamodel)
#    if vgamodel=="qxl":
#        model.set('ram','65536')
#        model.set('vram','65536')
#        model.set('vgamem','16384')
#    else:
#        del model.attrib["ram"]
#        del model.attrib["vram"]
#        del model.attrib["vgamem"]
#        model.remove('vram');
    newxml=ET.tostring(video)
    print (newxml)
    if dom0.isActive()==True:
        dom0.destroy()
#libvirt.libvirtError: Operation not supported: persistent update of device 'video' is not supported
#libvirt.libvirtError: Operation not supported: persistent detach of device 'video' is not supported
#    dom0.detachDeviceFlags(newxml)
    result=dom0.create()

xml = dom0.XMLDesc(0)

state="off"
if dom0.isActive()==True:
    state="on"

#upload passwort to site
response = requests.post(config['syncurl']['cmdresponse'], data={'command': command, 'arguments': arguments, "result": result, "xml": xml, "state": state})
