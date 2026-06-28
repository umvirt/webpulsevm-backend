#!/usr/bin/env python3

import requests
import os
import json

from subprocess import check_output

# Open config file
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

request = requests.get(config['syncurl']['client'])
ip=request.text
ip.strip(ip)
lastip=""

# Get current client IP-address
if os.path.exists('client'):
    f = open('client', 'r')
    lastip=f.read()
    f.close()

# Debug
#print (lastip)
#print (lastip==ip)

# Get firewall rules template
if os.path.exists('firewall.tpl'):
    f = open('firewall.tpl', 'r')
    template=f.read()
    f.close()

if ip:

    cmd=template.replace("%ip%",ip)

#print(ip,template, cmd)
#subprocess.call(cmd)
#os.system(cmd)
    result=check_output(cmd,shell=True)
#print "---"
#print result
    response = requests.post(config['syncurl']['firewall'], data={'result': result, 'ip':ip})
#    print (response.status_code)
#    print (response.text)

if(ip!=lastip):
    f = open('client', 'w')
    f.write(ip)
    f.close()

    if(lastip):
        cmd=template.replace("%ip%",lastip)

        result=check_output(cmd,shell=True)
        print ("revoke previous user access")
#        print (response.status_code)
#        print (response.text)
