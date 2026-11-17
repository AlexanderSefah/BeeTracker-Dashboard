#!/bin/bash

# Script to move the mediamtx service file and the enalbe the service

USERNAME=vagrant

sudo mv /home/${USERNAME}/bee-tracker/mediamtx.service /etc/systemd/system
sudo systemctl enable mediamtx.service
