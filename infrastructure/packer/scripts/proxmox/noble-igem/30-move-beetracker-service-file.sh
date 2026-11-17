#!/bin/bash

cd /home/vagrant/bee-tracker
mv -v ./beetracker.service /etc/systemd/system/

sudo systemctl enable beetracker.service
