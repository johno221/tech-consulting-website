# Deployment checklist

1. Edit `site.config.json` and replace company, contact, domain and legal placeholders.
2. Build locally with `python3 scripts/build.py`.
3. Create or use an existing Route 53 public hosted zone.
4. Copy `infrastructure/terraform.tfvars.example` to `terraform.tfvars` and fill in the values.
5. Run `terraform init`, `terraform plan`, and `terraform apply`.
6. Add Terraform outputs to GitLab CI/CD variables: `AWS_ROLE_ARN`, `S3_BUCKET`, `CLOUDFRONT_DISTRIBUTION_ID`, `DOMAIN_NAME`.
7. Push to the `main` branch.

The ACM certificate is created in `us-east-1`, as required by CloudFront.
