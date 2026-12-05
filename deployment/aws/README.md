# AWS deployment blueprint
For a demo: build/push the Docker image to ECR, run on ECS Fargate behind an Application Load Balancer, store durable data in S3 and secrets in Secrets Manager, and use CloudWatch logs/alarms. Restrict IAM roles, enable TLS, encrypt storage, and never upload real cardholder data. No AWS resources are created by this repository.
