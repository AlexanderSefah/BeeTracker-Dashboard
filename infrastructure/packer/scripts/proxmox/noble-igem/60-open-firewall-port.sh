#!/bin/bash

# Script to open hls streaming firewall port

sudo firewall-cmd --zone=public --add-port=8888/tcp --permanent
sudo firewall-cmd --reload
