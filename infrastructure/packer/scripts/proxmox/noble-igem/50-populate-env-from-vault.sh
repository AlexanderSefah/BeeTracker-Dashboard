#!/bin/bash

echo "SUPABASE_URL=$SUPABASE_URL" >> /home/vagrant/bee-tracker/.env
echo "SUPABASE_KEY=$SUPABASE_KEY " >> /home/vagrant/bee-tracker/.env
echo "RTSP_URL=$RTSP_URL:8554/cam" >> /home/vagrant/bee-tracker/.env
echo "PUBLISH_URL=rtsp://localhost:8554/processed" >> /home/vagrant/bee-tracker/.env
echo "USE_CLOUD=0" >> /home/vagrant/bee-tracker/.env
echo "USE_LOCAL=1" >> /home/vagrant/bee-tracker/.env
