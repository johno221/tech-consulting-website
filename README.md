# Tech Consulting Website

Public static company website and a small DevOps portfolio project.

The repository demonstrates a complete delivery flow from a zero-dependency static website through GitLab CI/CD to a secure AWS deployment.

## Website type

A responsive Slovak company presentation website built with HTML and CSS. A small Python script generates the final files from templates and one central configuration file.

The site contains:

- service presentation,
- technology stack,
- cooperation process,
- public hourly rate,
- contact information,
- legal and privacy placeholders.

## Architecture

```text
Visitor → Route 53 → CloudFront + HTTPS → Private S3 bucket
```

Deployment:

```text
git push → GitLab CI/CD → Python build → AWS OIDC → S3 sync → CloudFront invalidation
```

## Technologies

- HTML5 and CSS3
- Python 3 build script without external packages
- GitLab CI/CD
- Terraform
- Amazon S3
- Amazon CloudFront with Origin Access Control
- Amazon Route 53
- AWS Certificate Manager
- AWS IAM and GitLab OIDC

## Local preview

```bash
python3 scripts/build.py
python3 -m http.server 8080 --directory dist
```

Open `http://localhost:8080`.

## Customization

Edit all company data in one place:

```text
site.config.json
```

Website templates are in `src/` and AWS infrastructure is in `infrastructure/`.

## AWS deployment

```bash
cd infrastructure
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan
terraform apply
```

Add these Terraform outputs as GitLab CI/CD variables:

- `AWS_ROLE_ARN`
- `S3_BUCKET`
- `CLOUDFRONT_DISTRIBUTION_ID`
- `DOMAIN_NAME`

The deployment job runs from the `main` branch.

## Security

- Private S3 bucket.
- CloudFront Origin Access Control.
- Short-lived AWS credentials through GitLab OIDC.
- No permanent AWS access keys in GitLab.
- Deployment role restricted to this project and branch.

## Before publishing

Replace all placeholder company, domain, contact and legal data. Review the privacy text according to the services actually used by the website.
