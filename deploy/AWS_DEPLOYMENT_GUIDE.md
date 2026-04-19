# AWS Deployment Guide

This guide provides step-by-step instructions for deploying the Location-Based Service Finder to AWS.

## Architecture Overview

The application is deployed on AWS using the following services:
- **ECS Fargate**: Container orchestration for backend and frontend
- **RDS MySQL**: Managed relational database
- **S3**: Static file storage
- **CloudFront**: CDN for global content delivery
- **ECR**: Container image registry
- **ALB**: Application Load Balancer
- **VPC**: Virtual network infrastructure

## Prerequisites

1. AWS Account with appropriate IAM permissions
2. AWS CLI installed and configured
3. Docker installed locally
4. Git installed
5. Google Maps API key
6. Domain name (optional, for custom domain)

## Step 1: Prepare AWS Account

### Create IAM User for Deployment

```bash
# Create user
aws iam create-user --user-name locfin-deployer

# Attach policies
aws iam attach-user-policy \
  --user-name locfin-deployer \
  --policy-arn arn:aws:iam::aws:policy/AdministratorAccess

# Create access keys
aws iam create-access-key --user-name locfin-deployer
```

### Configure AWS CLI

```bash
aws configure
# Enter Access Key ID
# Enter Secret Access Key
# Enter default region (e.g., us-east-1)
# Enter default output format (json)
```

## Step 2: Create Container Images

### Build Backend Image

```bash
# From project root
docker build -f deploy/docker/Dockerfile.backend -t location-fin-backend:latest .
```

### Build Frontend Image

```bash
docker build -f deploy/docker/Dockerfile.frontend -t location-fin-frontend:latest .
```

## Step 3: Push Images to ECR

### Create ECR Repositories

```bash
# Backend repository
aws ecr create-repository \
  --repository-name location-fin-backend \
  --region us-east-1

# Frontend repository
aws ecr create-repository \
  --repository-name location-fin-frontend \
  --region us-east-1
```

### Push Images

```bash
# Get login token
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Set variables
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=us-east-1

# Tag and push backend
docker tag location-fin-backend:latest \
  $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-backend:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-backend:latest

# Tag and push frontend
docker tag location-fin-frontend:latest \
  $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-frontend:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-frontend:latest
```

## Step 4: Create Database Password Secret

```bash
aws secretsmanager create-secret \
  --name LocationFinDBPassword \
  --description "RDS Master Password for Location Fin" \
  --secret-string '{"password":"YourSecurePassword123!"}' \
  --region us-east-1
```

## Step 5: Deploy CloudFormation Stack

### Create Stack

```bash
aws cloudformation create-stack \
  --stack-name location-fin-prod \
  --template-body file://deploy/cloudformation/template.yaml \
  --parameters \
    ParameterKey=GoogleMapsApiKey,ParameterValue=YOUR_GOOGLE_MAPS_API_KEY \
    ParameterKey=Environment,ParameterValue=production \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

### Monitor Stack Creation

```bash
# Check stack status
aws cloudformation describe-stacks \
  --stack-name location-fin-prod \
  --region us-east-1

# View stack events
aws cloudformation describe-stack-events \
  --stack-name location-fin-prod \
  --region us-east-1
```

### Wait for Completion

```bash
aws cloudformation wait stack-create-complete \
  --stack-name location-fin-prod \
  --region us-east-1
```

## Step 6: Get Stack Outputs

```bash
aws cloudformation describe-stacks \
  --stack-name location-fin-prod \
  --query 'Stacks[0].Outputs' \
  --region us-east-1
```

This will output:
- Database endpoint
- ECR repository URIs
- VPC and subnet IDs
- ECS cluster information

## Step 7: Deploy ECS Services

### Create Task Definition for Backend

```bash
aws ecs register-task-definition \
  --family location-fin-backend \
  --network-mode awsvpc \
  --requires-compatibilities FARGATE \
  --cpu 256 \
  --memory 512 \
  --container-definitions file://deploy/ecs/backend-task-definition.json \
  --region us-east-1
```

### Create Task Definition for Frontend

```bash
aws ecs register-task-definition \
  --family location-fin-frontend \
  --network-mode awsvpc \
  --requires-compatibilities FARGATE \
  --cpu 256 \
  --memory 512 \
  --container-definitions file://deploy/ecs/frontend-task-definition.json \
  --region us-east-1
```

### Create ECS Services

```bash
# Backend service
aws ecs create-service \
  --cluster location-fin-cluster \
  --service-name location-fin-backend \
  --task-definition location-fin-backend \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
  --region us-east-1

# Frontend service
aws ecs create-service \
  --cluster location-fin-cluster \
  --service-name location-fin-frontend \
  --task-definition location-fin-frontend \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx,subnet-yyy],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
  --region us-east-1
```

## Step 8: Configure Application Load Balancer

### Create ALB

```bash
aws elbv2 create-load-balancer \
  --name location-fin-alb \
  --subnets subnet-xxx subnet-yyy \
  --security-groups sg-xxx \
  --region us-east-1
```

### Create Target Groups

```bash
# Backend target group
aws elbv2 create-target-group \
  --name location-fin-backend-tg \
  --protocol HTTP \
  --port 8000 \
  --vpc-id vpc-xxx \
  --target-type ip \
  --region us-east-1

# Frontend target group
aws elbv2 create-target-group \
  --name location-fin-frontend-tg \
  --protocol HTTP \
  --port 3000 \
  --vpc-id vpc-xxx \
  --target-type ip \
  --region us-east-1
```

### Create Listeners

```bash
# Backend listener
aws elbv2 create-listener \
  --load-balancer-arn arn:aws:elasticloadbalancing:... \
  --protocol HTTP \
  --port 8000 \
  --default-actions Type=forward,TargetGroupArn=arn:aws:elasticloadbalancing:... \
  --region us-east-1

# Frontend listener
aws elbv2 create-listener \
  --load-balancer-arn arn:aws:elasticloadbalancing:... \
  --protocol HTTP \
  --port 3000 \
  --default-actions Type=forward,TargetGroupArn=arn:aws:elasticloadbalancing:... \
  --region us-east-1
```

## Step 9: Set Up Route 53 (Optional)

For custom domain mapping:

```bash
# Create hosted zone
aws route53 create-hosted-zone \
  --name yourdomain.com \
  --caller-reference $(date +%s)

# Create alias record pointing to ALB
aws route53 change-resource-record-sets \
  --hosted-zone-id ZONE_ID \
  --change-batch file://route53-changes.json
```

## Step 10: Configure Auto Scaling

### Create Auto Scaling Target

```bash
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --resource-id service/location-fin-cluster/location-fin-backend \
  --scalable-dimension ecs:service:DesiredCount \
  --min-capacity 2 \
  --max-capacity 10 \
  --region us-east-1
```

### Create Scaling Policy

```bash
aws application-autoscaling put-scaling-policy \
  --policy-name backend-scaling-policy \
  --service-namespace ecs \
  --resource-id service/location-fin-cluster/location-fin-backend \
  --scalable-dimension ecs:service:DesiredCount \
  --policy-type TargetTrackingScaling \
  --target-tracking-scaling-policy-configuration file://scaling-policy.json \
  --region us-east-1
```

## Step 11: Set Up Monitoring and Logging

### Create CloudWatch Dashboards

```bash
aws cloudwatch put-dashboard \
  --dashboard-name LocationFin \
  --dashboard-body file://cloudwatch-dashboard.json \
  --region us-east-1
```

### Create Alarms

```bash
# High CPU alarm
aws cloudwatch put-metric-alarm \
  --alarm-name location-fin-high-cpu \
  --alarm-description "Alert when CPU is high" \
  --metric-name CPUUtilization \
  --namespace AWS/ECS \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --region us-east-1
```

## Step 12: Verify Deployment

```bash
# Check ECS services
aws ecs describe-services \
  --cluster location-fin-cluster \
  --services location-fin-backend location-fin-frontend \
  --region us-east-1

# Check ALB status
aws elbv2 describe-load-balancers \
  --region us-east-1

# Check RDS instance
aws rds describe-db-instances \
  --db-instance-identifier locfin-mysql \
  --region us-east-1
```

## Cleanup

To remove all resources:

```bash
# Delete ECS services
aws ecs update-service \
  --cluster location-fin-cluster \
  --service location-fin-backend \
  --desired-count 0 \
  --region us-east-1

# Delete CloudFormation stack
aws cloudformation delete-stack \
  --stack-name location-fin-prod \
  --region us-east-1

# Wait for deletion
aws cloudformation wait stack-delete-complete \
  --stack-name location-fin-prod \
  --region us-east-1
```

## Troubleshooting

### Task Won't Start
- Check CloudWatch logs: `aws logs tail /ecs/location-fin-backend --follow`
- Verify security groups allow necessary traffic
- Check IAM permissions

### Database Connection Issues
- Verify security group allows inbound on port 3306
- Check RDS status
- Verify credentials in Secrets Manager

### ALB Not Routing Traffic
- Check target group health checks
- Verify security groups on both ALB and targets
- Check listener configuration

## Scaling the Deployment

### Increase Task Count

```bash
aws ecs update-service \
  --cluster location-fin-cluster \
  --service location-fin-backend \
  --desired-count 4 \
  --region us-east-1
```

### Scale RDS

```bash
aws rds modify-db-instance \
  --db-instance-identifier locfin-mysql \
  --db-instance-class db.t3.small \
  --apply-immediately \
  --region us-east-1
```

## Cost Optimization

1. Use Fargate Spot instances for non-critical workloads
2. Set up Lambda functions for scheduled auto-scaling
3. Use VPC endpoints for AWS service access
4. Enable S3 and CloudFront for static content
5. Configure appropriate retention policies for logs

## Next Steps

1. Set up CI/CD pipeline with GitHub Actions
2. Configure custom domain and SSL/TLS
3. Implement backup and disaster recovery plan
4. Set up development and staging environments
5. Create runbooks for common operational tasks
