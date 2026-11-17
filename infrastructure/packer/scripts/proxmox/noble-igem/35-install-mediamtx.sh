#!/bin/bash

# Shell script to download and create the mediamtx service to stream the 
# tracked bee feed via hls

USERNAME=vagrant
VER=1.21.1
curl -LO "https://github.com/bluenviron/mediamtx/releases/download/${VER}/mediamtx_${VER}_linux_amd64.tar.gz"
tar xzf mediamtx_${VER}_linux_amd64.tar.gz
# From man install - This install program copies files (often just compiled) into destination locations you choose.
sudo install -m 755 mediamtx /usr/local/bin/
sudo mkdir -p /etc/mediamtx
sudo mv -v /home/${USERNAME}/bee-tracker/mediamtx.yml /etc/mediamtx/

# Create the service account user for mediamtx 
sudo useradd -r -s /usr/sbin/nologin mediamtx
