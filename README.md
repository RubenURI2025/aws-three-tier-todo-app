# AWS Three-Tier To-Do List Application

A production-style three-tier web app built on AWS demonstrating secure VPC design, load balancing, and full-stack integration.

## Architecture
- **Presentation tier**: Nginx + HTML/JavaScript frontend served via Application Load Balancer (ALB)  
- **Application tier**: Python Flask REST API on EC2 (private subnet)  
- **Data tier**: Amazon RDS MySQL (private subnet) with persistent `todos` table  

## Features
- Add tasks via browser form  
- View all tasks in real-time  
- Delete tasks (added in v2)  
- Persistent storage in RDS  
- Secure VPC with public/private subnets, NAT Gateway, security group chaining

## Key AWS components used
- VPC (public/private subnets across AZs)
- EC2 (public web tier + private app tier)
- Application Load Balancer
- RDS MySQL
- Security Groups
- NAT Gateway for private outbound
- Route tables

## Security measures
- RDS in private subnet (no public access)
- Security group chaining: only app tier can reach RDS on 3306
- Flask API protected with CORS
- No hard-coded credentials in code

## How to run locally (for demo)
1. `pip install -r requirements.txt`
2. Set environment variable: `export MYSQL_PASSWORD=your-password`
3. `python3 app.py`
4. Open `index.html` in browser

## Lessons learned
- Configuring NAT Gateway and private subnet outbound routing
- Chaining security groups correctly
- Handling CORS for browser-to-API calls
- Debugging RDS connection timeouts (error 2002/110)

Feel free to clone and run — feedback welcome!
