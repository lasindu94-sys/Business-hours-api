# 🕐 Business Hours API

A clean, fast REST API built with Python & FastAPI that returns standard business hours for common business types — restaurants, banks, pharmacies, gyms, and more.

---

## 📦 What's Included

| File | Purpose |
|------|---------|
| `app/main.py` | API routes and endpoints |
| `app/data.py` | All business hours data |
| `app/models.py` | Response data structures |
| `app/utils.py` | Open/closed status logic |
| `requirements.txt` | Python dependencies |
| `Procfile` | Deployment config for Railway/Render |

---

## 🚀 Endpoints

### `GET /business-types`
List all supported business types.

**Optional query:** `?category=food` (food, finance, health, retail, services, government, education, entertainment)

**Example response:**
```json
{
  "count": 3,
  "business_types": [
    { "type": "restaurant", "label": "Restaurant", "category": "food" },
    { "type": "cafe", "label": "Cafe / Coffee Shop", "category": "food" }
  ]
}
```

---

### `GET /hours/{business_type}`
Get the full weekly schedule for a business type.

**Optional query:** `?country=UK` (US, UK, AU — defaults to US)

**Example:** `/hours/bank?country=UK`

**Example response:**
```json
{
  "business_type": "bank",
  "label": "Bank",
  "category": "finance",
  "country": "UK",
  "hours": {
    "monday": { "open": "09:00", "close": "16:30", "closed": false },
    "saturday": { "open": "09:00", "close": "12:00", "closed": false },
    "sunday": { "open": null, "close": null, "closed": true }
  },
  "notes": "Banks are typically closed on public holidays.",
  "timezone_note": "Hours are in local time. Always verify with the specific location."
}
```

---

### `GET /status/{business_type}`
Check if a business is open at a specific day and time.

**Required queries:** `?day=friday&time=14:30`
**Optional query:** `?country=US`

**Example:** `/status/pharmacy?day=sunday&time=11:00`

**Example response:**
```json
{
  "business_type": "pharmacy",
  "label": "Pharmacy",
  "country": "US",
  "day": "sunday",
  "time_checked": "11:00",
  "is_open": true,
  "message": "Open. Closes at 16:00 (5h 0m remaining).",
  "schedule": { "open": "10:00", "close": "16:00", "closed": false }
}
```

---

## 🛠️ Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
uvicorn app.main:app --reload

# 3. Open in browser
# http://localhost:8000
# http://localhost:8000/docs  ← Interactive API docs
```

---

## ☁️ Deploy to Railway (Free & Easy)

1. Go to [railway.app](https://railway.app) and sign up (free)
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Push this project to a GitHub repo first (also free)
4. Railway auto-detects Python and deploys it
5. Your API will be live at a public URL like `https://your-app.railway.app`

> ✅ Railway gives you $5/month free credits — more than enough for a side project

---

## 💰 Sell on RapidAPI

1. Go to [rapidapi.com/provider](https://rapidapi.com/provider) and create a free account
2. Click **"Add New API"**
3. Enter your Railway URL as the base URL
4. Add your endpoints (copy from this README)
5. Set up pricing tiers:
   - **Free:** 100 requests/day
   - **Basic ($9/mo):** 10,000 requests/day
   - **Pro ($29/mo):** Unlimited
6. Publish — RapidAPI handles all billing and API keys for you!

---

## 🗂️ Supported Business Types

| Type | Category |
|------|----------|
| restaurant, cafe, fast_food, bakery, bar | food |
| bank, atm | finance |
| pharmacy, hospital, dental_clinic, gym | health |
| grocery_store, department_store, convenience_store | retail |
| post_office, gas_station, laundromat, barbershop | services |
| government_office | government |
| school, library | education |
| cinema, museum | entertainment |

---

## 📈 Roadmap Ideas
- Add more countries (CA, AU, IN, SG, etc.)
- Add holiday detection per country
- Add individual named businesses (via Google Places integration)
- Add webhook support for open/close alerts

---

Built with ❤️ using [FastAPI](https://fastapi.tiangolo.com/)
