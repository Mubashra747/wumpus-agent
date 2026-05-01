# Vercel Deployment Guide

## Prerequisites
- Vercel account (free at vercel.com)
- MongoDB Atlas account (free tier available at mongodb.com/cloud/atlas)
- Git repository

## Step 1: Set up MongoDB

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free account and new cluster
3. In **Network Access**, add your IP address (or 0.0.0.0 for all)
4. Create a database user with username and password
5. Copy your connection string: `mongodb+srv://username:password@cluster.mongodb.net/wumpus_agent?retryWrites=true&w=majority`

## Step 2: Deploy to Vercel

### Option A: Via GitHub (Recommended)
1. Push your project to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Select your GitHub repository
5. In **Environment Variables**, add:
   ```
   MONGODB_URI = your_connection_string_here
   ```
6. Click "Deploy"

### Option B: Via Vercel CLI
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd d:\Wumpus Agent
vercel

# Add environment variable when prompted
# MONGODB_URI = your_connection_string_here
```

## Step 3: Test the Deployment

After deployment:
1. Vercel will give you a URL (e.g., `https://wumpus-agent.vercel.app`)
2. Open the URL in your browser
3. Click "Start Simulation" to test

## Structure

```
/api/              # Vercel serverless functions
  ├── ask.py       # ASK endpoint
  ├── tell.py      # TELL endpoint
  ├── reset.py     # RESET endpoint
  ├── kb.py        # MongoDB Knowledge Base
  ├── cnf.py       # CNF conversion
  └── resolution.py # Resolution algorithm

/Frontend/         # Static files (HTML, CSS, JS)
  ├── index.html
  ├── script.js
  └── style.css

/backend/          # Local development (Flask)
  └── ...
```

## Local Development

For local testing, still use:
```bash
cd "d:\Wumpus Agent"
python -m backend.app
```

The frontend will auto-detect `localhost` and use the local Flask server.

## Environment Variables

Create a `.env` file in your project root for local development:
```
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/wumpus_agent
```

## Troubleshooting

- **MongoDB Connection Error**: Check your connection string and IP whitelist in MongoDB Atlas
- **CORS Issues**: The serverless functions include CORS headers
- **Function Timeouts**: MongoDB queries should complete within 10 seconds
