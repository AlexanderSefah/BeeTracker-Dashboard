locals { timestamp = regex_replace(timestamp(), "[- TZ:]", "") }

# Packer Proxmox Plugin Docs
# https://github.com/hashicorp/packer-plugin-proxmox/tree/main/docs
packer {
  required_plugins {
    virtualbox = {
      version = ">= 1.2.4"
      source  = "github.com/hashicorp/proxmox"
    }
  }
}

# source blocks are generated from your builders; a source can be referenced in
# build blocks. A build block runs provisioner and post-processors on a
# source. Read the documentation for source blocks here:
# https://www.packer.io/docs/from-1.5/blocks/source
# https://github.com/burkeazbill/ubuntu-22-04-packer-fusion-workstation/blob/master/ubuntu-2204-daily.pkr.hcl
source "proxmox-iso" "proxmox-noble-ubuntu-igem-system82" {
  boot_command = [
    "e<wait>",
    "<down><down><down>",
    "<end><bs><bs><bs><bs><wait>",
    "autoinstall ds=nocloud-net\\;s=http://{{ .HTTPIP }}:{{ .HTTPPort }}/ ---<wait>",
    "<f10><wait>"
  ]
  boot_iso {
    type="scsi"
    iso_file="local:iso/${var.iso_file}"
    unmount=true
    iso_checksum="${var.iso_checksum}"
  }
  boot_wait = "5s"
  cores     = "${var.NUMBEROFCORES}"
  node      = "${local.NODENAME1}"
  username  = "${local.TOKEN_ID}"
  token     = "${local.TOKEN_VALUE}"
  cpu_type  = "host"
  disks {
    disk_size    = "${var.DISKSIZE}"
    storage_pool = "${var.STORAGEPOOL}"
    type         = "scsi"
    io_thread    = true
    format       = "raw"
  }
  http_directory   = "subiquity/http"
  http_bind_address = "${var.BIND_ADDRESS}"
  http_port_max    = 9200
  http_port_min    = 9001
  memory           = "${var.MEMORY}"

  network_adapters {
    bridge = "vmbr0"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr1"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr2"
    model  = "virtio"
  }

  os                       = "l26"
  proxmox_url              = "${local.URL}"
  insecure_skip_tls_verify = true
  qemu_agent               = true
  cloud_init               = true
  cloud_init_storage_pool  = "local"
  # io thread option requires virtio-scsi-single controller
  scsi_controller         = "virtio-scsi-single"
  ssh_username             = "${local.SSHUSER}"
  ssh_password             = "${local.SSHPW}"
  ssh_timeout              = "22m"
  template_description     = "A Packer template for Ubuntu noble"
  vm_name                  = "${var.VMNAME}"
  tags                     = "${var.TAGS}"
}

source "proxmox-iso" "proxmox-noble-ubuntu-igem-system83" {
  boot_command = [
    "e<wait>",
    "<down><down><down>",
    "<end><bs><bs><bs><bs><wait>",
    "autoinstall ds=nocloud-net\\;s=http://{{ .HTTPIP }}:{{ .HTTPPort }}/ ---<wait>",
    "<f10><wait>"
  ]
  boot_iso {
    type="scsi"
    iso_file="local:iso/${var.iso_file}"
    unmount=true
    iso_checksum="${var.iso_checksum}"
  }
  boot_wait = "5s"
  cores     = "${var.NUMBEROFCORES}"
  node      = "${local.NODENAME2}"
  username  = "${local.TOKEN_ID}"
  token     = "${local.TOKEN_VALUE}"
  cpu_type  = "host"
  disks {
    disk_size    = "${var.DISKSIZE}"
    storage_pool = "${var.STORAGEPOOL}"
    type         = "virtio"
    io_thread    = true
    format       = "raw"
  }
  http_directory   = "subiquity/http"
  http_bind_address = "${var.BIND_ADDRESS}"
  http_port_max    = 9200
  http_port_min    = 9001
  memory           = "${var.MEMORY}"

  network_adapters {
    bridge = "vmbr0"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr1"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr2"
    model  = "virtio"
  }

  os                       = "l26"
  proxmox_url              = "${local.URL}"
  insecure_skip_tls_verify = true
  qemu_agent               = true
  cloud_init               = true
  cloud_init_storage_pool  = "local"
  # io thread option requires virtio-scsi-single controller
  scsi_controller         = "virtio-scsi-single"
  ssh_username             = "${local.SSHUSER}"
  ssh_password             = "${local.SSHPW}"
  ssh_timeout              = "22m"
  template_description     = "A Packer template for Ubuntu noble"
  vm_name                  = "${var.VMNAME}"
  tags                     = "${var.TAGS}"
}

source "proxmox-iso" "proxmox-noble-ubuntu-igem-system84" {
  boot_command = [
    "e<wait>",
    "<down><down><down>",
    "<end><bs><bs><bs><bs><wait>",
    "autoinstall ds=nocloud-net\\;s=http://{{ .HTTPIP }}:{{ .HTTPPort }}/ ---<wait>",
    "<f10><wait>"
  ]
  boot_iso {
    type="scsi"
    iso_file="local:iso/${var.iso_file}"
    unmount=true
    iso_checksum="${var.iso_checksum}"
  }
  boot_wait = "5s"
  cores     = "${var.NUMBEROFCORES}"
  node      = "${local.NODENAME3}"
  username  = "${local.TOKEN_ID}"
  token     = "${local.TOKEN_VALUE}"
  cpu_type  = "host"
  disks {
    disk_size    = "${var.DISKSIZE}"
    storage_pool = "${var.STORAGEPOOL}"
    type         = "virtio"
    io_thread    = true
    format       = "raw"
  }
  http_directory   = "subiquity/http"
  http_bind_address = "${var.BIND_ADDRESS}"
  http_port_max    = 9200
  http_port_min    = 9001
  memory           = "${var.MEMORY}"

  network_adapters {
    bridge = "vmbr0"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr1"
    model  = "virtio"
  }
  network_adapters {
    bridge = "vmbr2"
    model  = "virtio"
  }

  os                       = "l26"
  proxmox_url              = "${local.URL}"
  insecure_skip_tls_verify = true
  qemu_agent               = true
  cloud_init               = true
  cloud_init_storage_pool  = "local"
  # io thread option requires virtio-scsi-single controller
  scsi_controller         = "virtio-scsi-single"
  ssh_username             = "${local.SSHUSER}"
  ssh_password             = "${local.SSHPW}"
  ssh_timeout              = "22m"
  template_description     = "A Packer template for Ubuntu noble"
  vm_name                  = "${var.VMNAME}"
  tags                     = "${var.TAGS}"
}

build {
  sources = ["source.proxmox-iso.proxmox-noble-ubuntu-igem-system82","source.proxmox-iso.proxmox-noble-ubuntu-igem-system83","source.proxmox-iso.proxmox-noble-ubuntu-igem-system84"]

  #############################################################################
  # Using the file provisioner to SCP this file to the instance 
  # Copies the needed SSH config file into the VM template so we can clone our
  # Application source code
  #############################################################################

  provisioner "file" {
    source      = "./config"
    destination = "/home/vagrant/.ssh/config"
  }

 #############################################################################
  # Using the file provisioner to SCP this file to the instance 
  # Copy the private key used to clone your source code -- make sure the public
  # key is in your GitHub account and you using a Deploy Key
  #############################################################################

  provisioner "file" {
    source      = "./id_ed25519_igems_connect_key"
    destination = "/home/vagrant/.ssh/id_ed25519"
  }

  ########################################################################################################################
  # Using the file provisioner to SCP this file to the instance 
  # Add .hcl configuration file to register an instance with Consul for dynamic DNS on the third interface
  ########################################################################################################################

  provisioner "file" {
    source      = "./system.hcl"
    destination = "/home/vagrant/"
  }

  ########################################################################################################################
  # Copy the node-exporter-consul-service.json file to the instance move this file to /etc/consul.d/ 
  # directory so that each node can register as a service dynamically -- which Prometheus can then 
  # scape and automatically find metrics to collect
  ########################################################################################################################

  provisioner "file" {
    source      = "../scripts/proxmox/noble-services/node-exporter-consul-service.json"
    destination = "/home/vagrant/"
  }

  ########################################################################################################################
  # Copy the consul.conf file to the instance to update the consul DNS to look on the internal port of 8600 to resolve
  # .consul domain lookups
  ########################################################################################################################

  provisioner "file" {
    source      = "../scripts/proxmox/noble-services/consul.conf"
    destination = "/home/vagrant/"
  }

  ########################################################################################################################
  # Copy the node_exporter service file to the template so that the instance can publish its own system metrics on the
  # metrics interface
  ########################################################################################################################

  provisioner "file" {
    source      = "../scripts/proxmox/noble-services/node-exporter.service"
    destination = "/home/vagrant/"
  }

  ########################################################################################################################
  # This is the script that will open the default firewall ports and create the default firewalld zones.
  ########################################################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/core-noble/post_install_prxmx-firewall-configuration.sh"]
  }

  ########################################################################################################################
  # These shell scripts are needed to create the cloud instance and register the instance with Consul DNS
  # Don't edit this
  ########################################################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts = ["../scripts/proxmox/core-noble/post_install_prxmx_ubuntu_2404.sh",
      "../scripts/proxmox/core-noble/post_install_prxmx_start-cloud-init.sh",
      "../scripts/proxmox/core-noble/post_install_prxmx_install_hashicorp_consul.sh",
    "../scripts/proxmox/core-noble/post_install_prxmx_update_dns_for_consul_service.sh"]
  }

  ########################################################################################################################
  # Script to change the bind_addr in Consul to the dynmaic Go lang call to
  # Interface ens20
  # https://www.consul.io/docs/troubleshoot/common-errors
  ########################################################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/core-noble/post_install_change_consul_bind_interface.sh"]
  }

  ############################################################################################
  # Script to give a dynamic message about the consul DNS upon login
  #
  # https://ownyourbits.com/2017/04/05/customize-your-motd-login-message-in-debian-and-ubuntu/
  #############################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/core-noble/post_install_update_dynamic_motd_message.sh"]
  }

  ############################################################################################
  # Script to install Prometheus Node Exporter dependencies for collecting hardware metrics
  #
  #############################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/core-noble/post_install_prxmx_ubuntu_install-prometheus-node-exporter.sh"]
  }

  ########################################################################################################################
  # Install Python uv 
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/10-install-uv.sh"]
  }

  ########################################################################################################################
  # Clone the BeeTracker repo and execute uv sync to get the required Python packages for this virtual env
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/20-clone-and-uv-sync.sh"]
  }

  ########################################################################################################################
  # Move BeeTracker service file into systemd
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/30-move-beetracker-service-file.sh"]
  }
  
  ########################################################################################################################
  # Move BeeTracker service file into systemd
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/35-install-mediamtx.sh",
                       "../scripts/proxmox/noble-igem/36-move-mediamtx-service.sh"]
  }

  ########################################################################################################################
  # Create dot env file
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/40-create-dot-env.sh"]
  }

  ########################################################################################################################
  # This block will read secret values from Vault and pass them to the shell script to add to the dot env file
  ########################################################################################################################

  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/50-populate-env-from-vault.sh"]
    environment_vars = ["SUPABASE_KEY=${local.SUPABASE_KEY}","SUPABASE_URL=${local.SUPABASE_URL}","RTSP_URL=${local.RTSP_URL}","PUBLISH_URL=${local.PUBLISH_URL}"]
  }

  ########################################################################################################################
  # Open firewall port for 8554
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/60-open-firewall-port.sh"]
  }
  ########################################################################################################################
  # Install Sqlite3 and Python3-sqlalchemy
  ########################################################################################################################
  
  provisioner "shell" {
    execute_command = "echo 'vagrant' | {{ .Vars }} sudo -E -S sh '{{ .Path }}'"
    scripts         = ["../scripts/proxmox/noble-igem/70-install-sqlite3.sh"]
  }

}
