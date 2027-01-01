# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
# An example to read for special S07: one Cloud Run service. All names are invented.
# Syntax checked, not deployed by us: no terraform plan and no apply was run.
# live.tfvars and test.tfvars give the values of the two environments.
variable "env" { type = string }
variable "region" { type = string }
variable "runs_as" { type = string }
variable "image" { type = string }
variable "min" { type = number }

resource "google_cloud_run_v2_service" "stella" {
  name     = "stella-${var.env}"
  location = var.region
  template {
    service_account = var.runs_as
    scaling {
      min_instance_count = var.min
      max_instance_count = 5
    }
    max_instance_request_concurrency = 10
    timeout                          = "60s"
    containers {
      image = var.image
      env {
        name = "MODEL_KEY"
        value_source {
          secret_key_ref {
            secret  = "model-key-${var.env}"
            version = "3"
          }
        }
      }
      startup_probe {
        http_get { path = "/ready" }
        period_seconds    = 5
        failure_threshold = 12
      }
      liveness_probe {
        http_get { path = "/live" }
        period_seconds    = 10
        failure_threshold = 3
      }
    }
  }
}
