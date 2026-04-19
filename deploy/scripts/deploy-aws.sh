#!/bin/bash
# Deployment script for AWS

set -e

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Location-Based Service Finder - AWS Deployment${NC}"
echo "=================================================="

# Check prerequisites
echo -e "${YELLOW}📋 Checking prerequisites...${NC}"

command -v aws >/dev/null 2>&1 || { echo -e "${RED}AWS CLI is required but not installed.${NC}" >&2; exit 1; }
command -v docker >/dev/null 2>&1 || { echo -e "${RED}Docker is required but not installed.${NC}" >&2; exit 1; }

# Get AWS Account ID
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=${AWS_REGION:-us-east-1}

echo -e "${GREEN}✅ Prerequisites check passed${NC}"
echo "Account ID: $ACCOUNT_ID"
echo "Region: $REGION"

# Prompt for Google Maps API Key
read -p "Enter your Google Maps API Key: " GOOGLE_MAPS_API_KEY

# Build Docker images
echo -e "${YELLOW}🐳 Building Docker images...${NC}"

docker build -f deploy/docker/Dockerfile.backend -t location-fin-backend:latest .
echo -e "${GREEN}✅ Backend image built${NC}"

docker build -f deploy/docker/Dockerfile.frontend -t location-fin-frontend:latest .
echo -e "${GREEN}✅ Frontend image built${NC}"

# Push to ECR
echo -e "${YELLOW}📤 Pushing images to ECR...${NC}"

aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com

docker tag location-fin-backend:latest $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-backend:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-backend:latest
echo -e "${GREEN}✅ Backend image pushed${NC}"

docker tag location-fin-frontend:latest $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-frontend:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/location-fin-frontend:latest
echo -e "${GREEN}✅ Frontend image pushed${NC}"

# Create CloudFormation stack
echo -e "${YELLOW}☁️  Creating CloudFormation stack...${NC}"

aws cloudformation create-stack \
  --stack-name location-fin-prod \
  --template-body file://deploy/cloudformation/template.yaml \
  --parameters \
    ParameterKey=GoogleMapsApiKey,ParameterValue=$GOOGLE_MAPS_API_KEY \
    ParameterKey=Environment,ParameterValue=production \
  --capabilities CAPABILITY_NAMED_IAM \
  --region $REGION

echo -e "${GREEN}✅ CloudFormation stack creation initiated${NC}"

# Wait for stack completion
echo -e "${YELLOW}⏳ Waiting for stack creation to complete...${NC}"

aws cloudformation wait stack-create-complete \
  --stack-name location-fin-prod \
  --region $REGION

echo -e "${GREEN}✅ Stack created successfully${NC}"

# Get outputs
echo -e "${YELLOW}📋 Stack Outputs:${NC}"

aws cloudformation describe-stacks \
  --stack-name location-fin-prod \
  --query 'Stacks[0].Outputs' \
  --region $REGION

echo -e "${GREEN}✨ Deployment complete!${NC}"
