# iGem Infrastructure

These files contain the templated code to build a Packer VM template for Proxmox VE and Terraform templates for deploying instances of the Packer Template.

These scripts will build a custom version of Ubuntu 24.04 that will run the Illinois Tech iGem source code and modify the Ubuntu server to install all dependencies and run on an internal university cloud. 

This platform also makes assumptions that there is a Hashicorp Vault for secrets management to prevent hardcoded secrets and configuration information being placed directly in the code.

## Customizations

During the provisioning phase, an `.env` file is generated with templated variable names -- that are replaced with managed secrets by Packer.

This project also requires access and secrets to be run on the university internal cloud platform.   

The project source code is general Python and ML code, but the infrastructure is highly tuned to our platform.
