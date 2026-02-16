# 🚀 Free Deployment Guide — MCC Gazette Scraper Bot

This guide covers **three free options** to keep your Telegram bot running 24/7, ordered from easiest to most flexible.

---

## Option 1: Render (Recommended — Easiest)

[Render](https://render.com) offers a **free Background Worker** tier — perfect for this bot since it's a long-running process, not a web server.

### Steps

1. **Push your code to GitHub**
   ```bash
   cd mcc-gazette-scraper
   git init
   git add .
   git commit -m "initial commit"
   ```
   - Go to [github.com/new](https://github.com/new) → create a **private** repo
   - Follow GitHub's instructions to push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/mcc-gazette-scraper.git
   git branch -M main
   git push -u origin main
   ```

2. **Sign up at [render.com](https://render.com)** (use your GitHub account)

3. **Create a new Background Worker**
   - Click **New +** → **Background Worker**
   - Connect your GitHub repo
   - Configure:

   | Setting            | Value                          |
   |--------------------|--------------------------------|
   | **Name**           | `mcc-gazette-scraper`          |
   | **Region**         | Singapore (closest to Maldives)|
   | **Runtime**        | Docker                         |
   | **Instance Type**  | Free                           |

4. **Add Environment Variables**
   - Go to **Environment** tab → add each variable from your `.env` file:

   | Key                  | Value                                |
   |----------------------|--------------------------------------|
   | `TELEGRAM_BOT_TOKEN` | Your bot token                       |
   | `TELEGRAM_CHAT_ID`   | Your chat ID                         |
   | `POLL_SECONDS`       | `1800`                               |
   | `ENABLE_TYPE_FILTER` | `true`                               |
   | `REQUIRED_TYPES`     | `ބީލަން,Bid,Tender,EOI,RFP,RFQ`     |
   | `SQLITE_PATH`        | `/data/state.db`                     |
   | `LOG_LEVEL`          | `INFO`                               |

5. **Add a Disk** (to keep SQLite data between deploys)
   - Go to **Disks** tab → **Add Disk**
   - Mount Path: `/data`
   - Size: `1 GB` (free)

6. Click **Create Background Worker** → Render will build and deploy automatically

> [!IMPORTANT]
> Render's free tier spins down after inactivity for **web services**, but **Background Workers stay running 24/7**.

> [!WARNING]
> **Never commit your `.env` file to GitHub** — it contains your bot token. The `.gitignore` already excludes it.

---

## Option 2: Koyeb (Alternative — Also Easy)

[Koyeb](https://www.koyeb.com) gives you a **free Docker container** that runs continuously.

### Steps

1. Push code to GitHub (same as Option 1, Step 1)

2. **Sign up at [koyeb.com](https://www.koyeb.com)** (GitHub login)

3. **Create a new App**
   - Click **Create App** → **GitHub**
   - Select your repo
   - Builder: **Dockerfile**
   - Instance type: **Free** (nano)
   - Region: Singapore

4. **Add environment variables** (same table as Option 1)

5. **Set the health check**
   - Protocol: **HTTP**
   - Port: `8080`
   - Path: `/healthz`

6. Deploy — Koyeb builds from your Dockerfile automatically

> [!NOTE]
> Koyeb uses **ephemeral storage**, so the SQLite database resets on each deploy. This is fine — the bot just re-checks already-sent notices won't match as "new" since only new gazette items trigger alerts.

---

## Option 3: Oracle Cloud Free Tier (Most Flexible — Forever Free VM)

Oracle Cloud offers **Always Free** ARM VMs with 1 GB RAM — a real server you fully control.

### Steps

1. **Sign up at [cloud.oracle.com](https://cloud.oracle.com)**
   - Create a free account (credit card required for verification, but never charged)

2. **Create a VM Instance**
   - Go to **Compute** → **Create Instance**
   - Shape: **VM.Standard.A1.Flex** (ARM) — 1 OCPU, 1 GB RAM
   - Image: **Ubuntu 22.04**
   - Download the SSH key

3. **SSH into your VM**
   ```bash
   ssh -i ~/your-key.pem ubuntu@YOUR_VM_IP
   ```

4. **Install Docker**
   ```bash
   sudo apt update && sudo apt install -y docker.io docker-compose
   sudo usermod -aG docker $USER
   # Log out and back in
   ```

5. **Clone your repo and configure**
   ```bash
   git clone https://github.com/YOUR_USERNAME/mcc-gazette-scraper.git
   cd mcc-gazette-scraper
   cp .env.example .env
   nano .env   # fill in your TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
   ```

6. **Start the bot**
   ```bash
   docker-compose up -d
   ```

7. **Verify it's running**
   ```bash
   docker-compose logs -f       # watch logs
   curl http://localhost:8080/healthz   # check health
   ```

> [!TIP]
> The bot auto-restarts on crash thanks to `restart: unless-stopped` in `docker-compose.yml`. After a VM reboot, run `docker-compose up -d` again (or enable Docker to start on boot with `sudo systemctl enable docker`).

---

## Quick Comparison

| Feature              | Render              | Koyeb              | Oracle Cloud        |
|----------------------|---------------------|---------------------|---------------------|
| **Setup difficulty** | ⭐ Easiest          | ⭐ Easy             | ⭐⭐⭐ Medium       |
| **Always running**   | ✅ Yes              | ✅ Yes              | ✅ Yes              |
| **Persistent data**  | ✅ Free disk        | ❌ Ephemeral        | ✅ Full disk        |
| **Custom domain**    | ❌ Not needed       | ❌ Not needed       | ✅ Available        |
| **Auto-deploy**      | ✅ On git push      | ✅ On git push      | ❌ Manual           |
| **Free forever**     | ✅                  | ✅                  | ✅                  |
| **Credit card**      | ❌ Not required     | ❌ Not required     | ⚠️ For verification |

---

## Verifying Your Deployment

After deploying with any option, confirm the bot is working:

1. **Check logs** — look for:
   ```
   MCC Gazette Scraper started. Poll every 1800s
   Poll: X items, Y new, Z relevant
   ```

2. **Test the health endpoint** (if accessible):
   ```bash
   curl https://your-app-url/healthz
   ```
   Expected response:
   ```json
   {"status": "ok", "last_poll": "...", "last_success": "..."}
   ```

3. **Wait for a gazette update** — the bot polls every 30 minutes and sends new bid notices to your Telegram chat automatically

---

## Updating the Bot

For **Render / Koyeb**: just push to GitHub — it auto-deploys.
```bash
git add .
git commit -m "update bot"
git push
```

For **Oracle Cloud**: SSH in and pull:
```bash
cd mcc-gazette-scraper
git pull
docker-compose up -d --build
```
