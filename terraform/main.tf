terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "image" {
  type        = string
  description = "Image Docker signee a deployer"
}

data "docker_image" "app" {
  name = var.image
}

resource "docker_container" "staging" {
  name          = "staging"
  image         = data.docker_image.app.id
  env           = ["APP_HOST=0.0.0.0"]
  security_opts = ["no-new-privileges"]
  restart       = "unless-stopped"

  capabilities {
    drop = ["ALL"]
  }

  ports {
    internal = 5000
    external = 5000
  }
}