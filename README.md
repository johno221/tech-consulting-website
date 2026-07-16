# Tech Consulting Website

Public company presentation website for DevOps, cloud infrastructure and technology consulting services.

The project demonstrates a complete workflow from frontend development through GitLab CI/CD to deployment in AWS.

## Website type

Static company presentation website built with Astro.

The generated HTML, CSS and JavaScript files are stored in a private Amazon S3 bucket and delivered through Amazon CloudFront.

## Architecture

```text
User
  |
  v
Amazon Route 53
  |
  v
Amazon CloudFront
  |
  v
Private Amazon S3 bucket
```

Deployment flow:

```text
Git push
  |
  v
GitLab CI/CD
  |
  +-- Install dependencies
  +-- Build Astro website
  +-- Authenticate to AWS using OIDC
  +-- Upload files to Amazon S3
  +-- Invalidate CloudFront cache
```

## Technologies

* Astro
* TypeScript
* HTML and CSS
* GitLab CI/CD
* Terraform
* Amazon S3
* Amazon CloudFront
* Amazon Route 53
* AWS Certificate Manager
* AWS IAM and OpenID Connect

## Key features

* Static and cost-efficient website
* Automated deployment from GitLab
* Infrastructure as Code using Terraform
* Private S3 bucket
* CloudFront Origin Access Control
* HTTPS using AWS Certificate Manager
* Custom domain managed by Route 53
* Short-lived AWS credentials using GitLab OIDC
* No permanent AWS access keys stored in GitLab

## Repository structure

```text
.
├── src/                 # Website source code
├── public/              # Static assets
├── infrastructure/      # Terraform configuration
├── .gitlab-ci.yml       # Build and deployment pipeline
└── README.md
```

## Local development

Install dependencies:

```bash
npm install
```

Start the local development server:

```bash
npm run dev
```

Build the production version:

```bash
npm run build
```

The generated website is stored in:

```text
dist/
```

## Deployment

Deployment is executed automatically after a successful pipeline on the `main` branch.

GitLab authenticates to AWS using OpenID Connect and assumes a dedicated IAM deployment role.

The pipeline uploads the generated website to Amazon S3 and creates a CloudFront cache invalidation.

## Infrastructure

AWS infrastructure is managed using Terraform.

The infrastructure includes:

* private Amazon S3 bucket,
* Amazon CloudFront distribution,
* CloudFront Origin Access Control,
* AWS Certificate Manager certificate,
* Amazon Route 53 DNS records,
* IAM role for GitLab CI/CD.

## Security

No AWS access key or secret access key is stored in the repository.

GitLab CI/CD receives temporary AWS credentials through OpenID Connect.

Terraform state files, local environment files and secrets must not be committed to the repository.

## Purpose

This repository serves as both a company website and a public demonstration of practical skills in:

* DevOps,
* AWS cloud infrastructure,
* CI/CD automation,
* Infrastructure as Code,
* cloud security,
* static website delivery.

## License

The source code is publicly visible for demonstration and educational purposes.

Website content, company branding, text and visual assets remain the property of their respective owner.
