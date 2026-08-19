# 🅿️ ParkVision AI — AI-Powered Smart Parking System

> **NVIDIA Internship Project** — Full-stack, GPU-accelerated smart parking management system demonstrating computer vision, predictive analytics, and real-time dashboards.

![ParkVision AI](https://img.shields.io/badge/AI-Computer%20Vision-6366f1?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi)
![React](https://img.shields.io/badge/React-18.3-61dafb?style=for-the-badge&logo=react)

---

## 🎯 Features

| Feature | Description |
|---------|-------------|
| 🚗 **Vehicle Detection** | YOLO v8/v10/v11 detects Car, Bike, Bus, Truck, Van |
| 🅿️ **Slot Mapping** | Admin draws polygons on canvas; AI remembers every slot |
| 📡 **Real-Time Occupancy** | WebSocket live updates every 4 seconds |
| 🔮 **Availability Prediction** | LSTM model predicts availability at 5/10/30/60 min |
| ⚠️ **Illegal Parking Detection** | Double parking, wrong direction, reserved misuse |
| 🌡️ **Parking Heatmap** | Most/least used slots visualized |
| 🚙 **Vehicle Tracking** | Entry/exit events with duration & fare |
| 💰 **Dynamic Pricing** | ₹30 base → ₹60 peak → ₹20 off-peak |
| 📊 **Analytics** | Daily/weekly/monthly trends + anomaly detection |
| 📄 **Reports** | PDF & CSV report generation |

---

## 🏗️ Architecture

```
SmartParkingAI/
├── backend/                    # FastAPI Python backend
│   ├── main.py                 # App entry point + lifespan
│   ├── api/
│   │   ├── parking.py          # Slot management + video upload
│   │   ├── vehicles.py         # Entry/exit + fare calculation
│   │   ├── analytics.py        # Heatmap, trends, forecasts
│   │   ├── reports.py          # PDF/CSV generation
│   │   └── websocket.py        # Live WebSocket push
│   ├── inference/
│   │   ├── yolo_detector.py    # YOLO v8/v10/v11 + sim mode
│   │   ├── slot_analyzer.py    # IoU overlap → occupancy
│   │   ├── predictor.py        # LSTM availability prediction
│   │   └── anomaly_detector.py # Isolation Forest anomalies
│   ├── services/
│   │   ├── pricing.py          # Dynamic fare engine
│   │   └── analytics_service.py
│   ├── models/db.py            # SQLAlchemy ORM models
│   ├── database/seed.py        # 90-day synthetic data seeder
│   └── simulation/engine.py    # Real-time simulation loop
├── frontend/                   # React + TypeScript + Tailwind
│   └── src/
│       ├── pages/
│       │   ├── Dashboard.tsx   # Live occupancy + slot grid
│       │   ├── Upload.tsx      # Video upload + YOLO analysis
│       │   ├── SlotMapping.tsx # Canvas slot drawing
│       │   ├── Vehicles.tsx    # Vehicle table + fare display
│       │   ├── Analytics.tsx   # Charts + heatmap + forecasts
│       │   ├── Pricing.tsx     # Dynamic pricing + calculator
│       │   └── Reports.tsx     # PDF/CSV report download
│       ├── services/api.ts     # All API calls
│       └── hooks/useWebSocket.ts
├── docker/
│   ├── docker-compose.yml
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── nginx.conf
└── database/                   # Schema reference
```

---

## 🚀 Quick Start

### Option A: ⚡ Deploying to Vercel (1-Click Ready)

1. Fork or import this repository on **[Vercel](https://vercel.com/new)** (`https://github.com/Bhuvanbhuvi1221/Smart-Parking-System.git`).
2. Vercel automatically detects `vercel.json` and builds the frontend.
3. *(Optional)* Set `VITE_API_URL` in Vercel Environment Variables if connecting to an external FastAPI backend URL.
4. Click **Deploy**!

> 💡 **Standalone Live Mode**: If deployed without a live API server, the Vercel app automatically runs in interactive standalone mode with real-time simulated parking updates, live forecasts, and full navigation.

### Option B: Local Development (Recommended)

**Backend:**
```bash
cd backend
pip3 install fastapi "uvicorn[standard]" sqlalchemy aiofiles python-multipart pydantic pydantic-settings scipy numpy scikit-learn pandas reportlab "opencv-python-headless" Pillow
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Open: **http://localhost:3000**

### Option C: Docker Compose

```bash
cd docker
docker-compose up --build
```

Open: **http://localhost:3000**

---

## 💰 Fare Pricing

| Rate Type | Rate | Condition |
|-----------|------|-----------|
| Car — Normal | ₹30/hr | Standard hours |
| Car — Peak | ₹60/hr | 5 PM – 9 PM |
| Car — Off-Peak | ₹20/hr | 10 PM – 5 AM |
| Bike | ₹15/hr | All hours |
| Truck | ₹60/hr | All hours |
| Bus | ₹50/hr | All hours |
| EV Slot | −15% | Any vehicle |
| Disabled Slot | −50% | Any vehicle |
| Reserved/VIP | ₹50/hr | base rate |

**Formula:** `Fare = ⌈duration_min / 60⌉ × hourly_rate`

---

## 🤖 AI Models

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Vehicle Detection | Ultralytics YOLO v8/v10/v11 | Detect vehicles in video frames |
| Multi-Object Tracking | ByteTrack | Persistent vehicle IDs |
| Occupancy Prediction | LSTM (PyTorch) | 5/10/30/60-min forecasts |
| Anomaly Detection | Isolation Forest (sklearn) | Congestion/violation alerts |

> **Simulation Mode**: When GPU/model unavailable, the system runs a built-in simulation engine generating realistic synthetic occupancy changes every 4 seconds.

---

## 🌐 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/parking/slots` | List all parking slots |
| `GET` | `/api/parking/occupancy` | Current occupancy stats + prediction |
| `POST` | `/api/parking/upload-video` | Upload video for YOLO analysis |
| `POST` | `/api/parking/slots/map` | Admin slot polygon registration |
| `GET` | `/api/parking/recommend` | AI slot recommendation |
| `GET` | `/api/vehicles/` | List tracked vehicles |
| `POST` | `/api/vehicles/entry` | Register vehicle entry |
| `POST` | `/api/vehicles/exit` | Process exit + compute fare |
| `GET` | `/api/analytics/heatmap` | Slot usage heatmap |
| `GET` | `/api/analytics/trends` | Daily/weekly/monthly trends |
| `GET` | `/api/analytics/forecast` | LSTM availability forecast |
| `GET` | `/api/analytics/anomalies` | Detected anomalies |
| `GET` | `/api/analytics/pricing` | Dynamic pricing info |
| `GET` | `/api/reports/generate` | Download PDF/CSV report |
| `WS` | `/ws/live` | Real-time occupancy stream |

---

## 🛠️ NVIDIA-Relevant Skills Demonstrated

- ✅ AI-powered Computer Vision (YOLO object detection)
- ✅ GPU-accelerated Deep Learning (CUDA/TensorRT optional via `USE_GPU=true`)
- ✅ Real-time Object Detection at 1 FPS
- ✅ Multi-object Tracking (ByteTrack)
- ✅ Predictive Analytics with LSTM Transformers
- ✅ Anomaly Detection with Isolation Forest
- ✅ FastAPI REST APIs + WebSocket
- ✅ React Dashboard with real-time updates
- ✅ Docker-based Deployment
- ✅ Database Design and Analytics (SQLite/PostgreSQL)

---

## 🔧 Environment Variables

```env
DATABASE_URL=sqlite:///./parkvision.db   # Default SQLite
USE_GPU=false                             # Set true for CUDA
YOLO_MODEL=yolov8n.pt                    # Model selection
REDIS_URL=redis://localhost:6379         # Optional caching
```

---

## 📡 WebSocket Events

```json
{
  "event": "tick",
  "occupancy": {
    "total": 100,
    "occupied": 62,
    "available": 38,
    "rate": 62.0,
    "free_rate": 38.0
  },
  "vehicle_events": [
    {"type": "entry", "vehicle_id": "SIM00042", "plate": "KA01AB1234", "slot": "A05", "rate_per_hour": 60}
  ],
  "anomaly": null,
  "timestamp": "2026-07-24T12:00:00"
}
```

---

*Built for NVIDIA Internship — demonstrating real-world AI for smart infrastructure.*
