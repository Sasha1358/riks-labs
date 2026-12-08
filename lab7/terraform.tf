terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "container_name" {
  description = "Назва контейнера"
  default     = "lab7-terraform-nginx"
}

variable "external_port" {
  description = "Зовнішній порт на хості"
  default     = 8088
}

resource "docker_image" "nginx" {
  name         = "nginx:latest"
  keep_locally = true
}

resource "docker_container" "web" {
  image = docker_image.nginx.image_id
  name  = var.container_name

  ports {
    internal = 80
    external = var.external_port
  }
}

output "ip" {
  value = docker_container.web.network_data[0].ip_address
}

output "url" {
  value = "http://localhost:${var.external_port}"
}
