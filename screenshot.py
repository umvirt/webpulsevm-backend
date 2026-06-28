#!/usr/bin/env python3

import libvirt
import sys
import io
import base64
import requests
import json
import datetime

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

from io import StringIO
from io import BytesIO

def saver(stream, data, file_):
    return file_.write(data)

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
except:
    print ('Failed to find the main domain')
    sys.exit(1)

# Create connection stream
st = conn.newStream(0)

# Create screenshot
dom0.screenshot(st,0,0)

# Create stream
inputf = BytesIO()

# Save screenshot image in stream
st.recvAll(saver, inputf)

# Close connection stream
ret = st.finish()

# Rewind stream to begining
inputf.seek(0)

# Add additional info to screenshot image

# Create image from stream
im = Image.open(inputf)
draw = ImageDraw.Draw(im)

# Create stream for output
outputf = BytesIO()

# Open font
font = ImageFont.truetype("DejaVuSans.ttf", 10)

# Init strings
str1=config['url']
str2=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Print strings shaddows
draw.text((1, 1),str1,(0,0,0),font=font)
draw.text((1, 11),str2,(0,0,0),font=font)

# Print strings
draw.text((0, 0),str1,(255,255,255),font=font)
draw.text((0, 10),str2,(255,255,255),font=font)

# Save modified image in output stream
im.save(outputf,format="JPEG")

# Get data from output stream
contents = outputf.getvalue()

# Encode data to base64
res=base64.b64encode(contents)

# Upload data
response = requests.post(config['syncurl']['screenshot'], data={'data': res})
