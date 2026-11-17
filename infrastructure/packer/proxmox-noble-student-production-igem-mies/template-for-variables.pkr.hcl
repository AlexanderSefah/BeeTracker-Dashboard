//  variables.pkr.hcl

// For those variables that you don't provide a default for, you must
// set them from the command line, a var-file, or the environment.

# This is the name of the node in the Cloud Cluster where to deploy the virtual instances
# We are going to create a template on each of the three nodes of the cluster
# That way we can randomly deploy VM instances on any node
locals {
  NODENAME1 = vault("/secret/data/NODENAME", "NODENAME1")
}

locals {
  NODENAME2 = vault("/secret/data/NODENAME", "NODENAME2")
}

locals {
  NODENAME3 = vault("/secret/data/NODENAME", "NODENAME3")
}

# This is essentially the USERNAME
locals {
  TOKEN_ID = vault("/secret/data/ACCESSKEY", "PK-USERNAME")
}

# This is essentially the PASSWORD or TOKEN VALUE
locals {
  TOKEN_VALUE = vault("/secret/data/SECRETKEY", "PK-TOKEN")
}

locals {
  URL = vault("/secret/data/URL", "NODE1")
}

locals {
  SSHPW = vault("/secret/data/SSH", "SSHPW")
}

locals {
  SSHUSER = vault("/secret/data/SSH", "SSHUSER")
}

locals {
  SUPABASE_URL = vault("/secret/data/IGEM", "SUPABASE_URL")
}

locals {
  SUPABASE_KEY = vault("/secret/data/IGEM", "SUPABASE_KEY")
}

locals {
  RTSP_URL = vault("/secret/data/IGEM", "RTSP_URL")
}

locals {
  PUBLISH_URL = vault("/secret/data/IGEM", "PUBLISH_URL")
}

variable "MEMORY" {
  type    = string
  default = "8192"
}

variable "DISKSIZE" {
  type    = string
  default = "25G"
}

variable "STORAGEPOOL" {
  type    = string
  default = "templatedisk"
}

variable "NUMBEROFCORES" {
  type    = string
  default = "2"
}

variable "BIND_ADDRESS" {
  type    = string
  default = "10.110.0.98"
}

# This is the name of the Virtual Machine Template you want to create
variable "VMNAME" {
  type    = string
  default = "igem-render-server-template"
}

variable "TAGS" {
  type = string
  default  = "student-production;jhajek;igem"
}

variable "iso_checksum" {
  type = string
  default =  "file:https://mirrors.edge.kernel.org/ubuntu-releases/24.04.4/SHA256SUMS"
}

# https://developer.hashicorp.com/terraform/language/values/variables#declaring-an-input-variable
variable "iso_file" {
  type    = string
  default = "ubuntu-24.04.4-live-server-amd64.iso"
}
