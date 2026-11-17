#!/bin/bash
##############################################################################
# Clone repo for BeeKeeper app
##############################################################################
cd /home/vagrant

#sudo -u vagrant git clone git@github.com:jhajek/beeTracker.git
sudo -u vagrant git clone git@gitlab.com:igem-iit/bee-tracker.git

cd ./bee-tracker

sudo -u vagrant /home/vagrant/.local/bin/uv sync


