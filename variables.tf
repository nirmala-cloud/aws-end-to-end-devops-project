variable "aws_region" {
  description = "AWS region for the DevOps project"
  type        = string
  default     = "eu-north-1"
}

variable "project_name" {
  description = "Name of the DevOps project"
  type        = string
  default     = "devops-project"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}
