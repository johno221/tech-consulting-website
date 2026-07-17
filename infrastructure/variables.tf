variable "project_name" {
  description = "Short project name used in AWS resource names."
  type        = string
  default     = "tech-consulting-website"
}

variable "aws_region" {
  description = "AWS region for S3 and IAM resources."
  type        = string
  default     = "eu-central-1"
}

variable "domain_name" {
  description = "Root domain, for example example.sk."
  type        = string
}

variable "hosted_zone_id" {
  description = "Existing Route 53 public hosted zone ID."
  type        = string
}

variable "gitlab_url" {
  description = "Public URL of the GitLab instance."
  type        = string
  default     = "https://gitlab.com"
}

variable "gitlab_project_path" {
  description = "GitLab namespace/project path."
  type        = string
}

variable "gitlab_branch" {
  description = "Only this branch can assume the AWS deployment role."
  type        = string
  default     = "main"
}

variable "gitlab_oidc_audience" {
  description = "Audience configured in GitLab CI and AWS OIDC."
  type        = string
  default     = "sts.amazonaws.com"
}

variable "tags" {
  description = "Common AWS tags."
  type        = map(string)
  default = {
    Project   = "tech-consulting-website"
    ManagedBy = "Terraform"
  }
}
