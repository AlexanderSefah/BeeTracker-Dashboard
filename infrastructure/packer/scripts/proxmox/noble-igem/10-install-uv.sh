#!/bin/bash
# Shell script to install uv and the UV dependencies
sudo apt update
sudo apt install -y python3-dev python3-setuptools pipx libgl1 ffmpeg

ls -l /home/vagrant/.ssh
# Install uv via pipx
sudo -u vagrant pipx install uv
# Append to the system path the pipx binary location
sudo -u vagrant echo 'export PATH=$PATH:/home/vagrant/.local/bin' >> /home/vagrant/.bashrc
