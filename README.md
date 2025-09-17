
# S3 Static Website Setup & Deploy Automation Script

This project contains a Python script that automates the setup and deployment of a static website to AWS S3.

## Project Overview

The script will:

- Create a new S3 bucket (if it doesn’t already exist)
- Configure the bucket for static website hosting
- Upload all website files (HTML, CSS, JS) from the local folder `Apple-Website` to the bucket
- Set correct permissions and metadata for public access
- Output the website URL at the end

## Project Structure
Apple-Website/
├── index.html
├── style.css
├── script.js
├── images/
│ └── (all image files)
script.py


- `Apple-Website/` : Folder containing all website files and images
- `script.py` : Python automation script
- `README.md` : Project documentation

## Prerequisites

- Python 3.x
- `boto3` library (`pip install boto3`)
- AWS account with proper IAM credentials configured

## How to Run

1. Clone or copy the repository to your local machine: python script.py
