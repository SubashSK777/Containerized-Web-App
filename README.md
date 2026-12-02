<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:21262d&height=260&section=header&text=Containerized-Web-App&fontSize=58&animation=fadeIn&fontColor=58a6ff&fontAlignY=38&desc=Lean%20Dockerized%20FastAPI%20Microservice%20with%20Health%20Checks&descAlignY=56&descAlign=50&descColor=8b949e" width="100%" />

[![Python](https://img.shields.io/badge/Python-3.12--slim-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-0.32.0-499848?style=for-the-badge&logo=gunicorn&logoColor=white)](https://www.uvicorn.org)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-Swagger%20UI-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)](https://swagger.io)

<br/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=58A6FF&center=true&vCenter=true&width=720&lines=Reproducible+Python+3.12-slim+Docker+container;Optimized+layer+caching+for+lightning-fast+rebuilds;Dedicated+%2Fhealth+endpoint+for+orchestrators+%26+probes;Zero+dependency+drift+with+pinned+ASGI+stack;Clean+build+context+enforced+via+.dockerignore" alt="Typing SVG" />
</p>

</div>

---

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Star-Struck.png" alt="Star-Struck" width="28" height="28" /> Why Containerized-Web-App?

In modern cloud-native environments, **"it works on my machine"** is an operational liability. Shipping Python web services without container isolation leads to mismatched runtimes, bloated images, slow CI builds, and silent failures behind load balancers.

Running uncontainerized services creates common DevOps bottlenecks:
- ❌ **Environment Drift** — Differences in OS libraries and Python versions break deployments across dev, staging, and prod.
- ❌ **Slow Image Rebuilds** — Poorly ordered Dockerfiles reinstall all packages on every single line of code change.
- ❌ **Blind Deployments** — Without a dedicated health check endpoint, orchestrators cannot verify if the service is actually ready for traffic.

**Containerized-Web-App** demonstrates clean containerization fundamentals: a lightweight `python:3.12-slim` FastAPI + Uvicorn service engineered with layer caching, `.dockerignore` hygiene, and a probe-ready `/health` endpoint.

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/High%20Voltage.png" width="28"/> Core DevOps Highlights

- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Shield.png" width="20"/> **Minimal Base Image (`python:3.12-slim`)** — Strips unnecessary OS packages to minimize image size and shrink the vulnerability surface.
- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" width="20"/> **Layer Caching Optimization** — Copies `requirements.txt` and runs `pip install --no-cache-dir` *before* copying `app.py`, preserving cached dependency layers across code edits.
- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Magnifying%20Glass%20Tilted%20Right.png" width="20"/> **Probe-Ready Health Check (`GET /health`)** — Returns deterministic JSON (`{"status": "healthy"}`) suitable for Docker `HEALTHCHECK`, Kubernetes readiness/liveness probes, and ALB target checks.
- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Locked.png" width="20"/> **Pinned Dependencies** — Locks `fastapi==0.115.0` and `uvicorn==0.32.0` for deterministic, repeatable builds.
- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Broom.png" width="20"/> **Clean Build Context (`.dockerignore`)** — Excludes `__pycache__/`, `*.pyc`, `.git/`, and `.gitignore` from being sent to the Docker daemon.
- <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Link.png" width="20"/> **Container-Aware Network Binding** — Binds Uvicorn to `0.0.0.0:8000` so traffic routed via `EXPOSE 8000` and host port mapping reaches the ASGI worker cleanly.

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Gear.png" width="28"/> Container & Request Architecture

```
Client / Load Balancer / Probe
              │
              │  HTTP :8000
              ▼
┌───────────────────────────────────────────────────────────┐
│  Docker Container (python:3.12-slim)                      │
│  ┌─────────────────────────────────────────────────────┐  │
│  │  Uvicorn ASGI Server (0.0.0.0:8000)                 │  │
│  └──────────────────────────┬──────────────────────────┘  │
│                             │                             │
│                             ▼                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │  FastAPI Application (app.py)                       │  │
│  │  • GET /        ──► Service status & metadata       │  │
│  │  • GET /health  ──► Liveness / readiness probe      │  │
│  │  • GET /docs    ──► Auto-generated OpenAPI UI       │  │
│  └─────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────┘
```

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Bar%20Chart.png" width="28"/> Dockerfile Design Comparison

<table width="100%">
<tr>
<th width="50%" align="center">❌ Naive Dockerfile</th>
<th width="50%" align="center">✅ Containerized-Web-App Dockerfile</th>
</tr>
<tr>
<td>

```dockerfile
FROM python:3.12
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["uvicorn", "app:app"]
```
- Full Debian image (~1 GB+)
- `COPY . .` invalidates `pip` cache on every code edit
- Keeps pip cache inside image layers
- Defaults to `127.0.0.1`, unreachable outside container

</td>
<td>

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```
- Slim base image for smaller footprint
- Dependency layer cached separately from `app.py`
- `--no-cache-dir` avoids bloated pip wheels
- Binds `0.0.0.0:8000` for container networking

</td>
</tr>
</table>

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/File%20Folder.png" width="28"/> Project Structure

```
Containerized-Web-App/
│
├── app.py             # 🚀 FastAPI application with root & health check endpoints
├── Dockerfile         # 🐳 Slim Python 3.12 container with optimized layer caching
├── requirements.txt   # 📌 Pinned production dependencies (FastAPI & Uvicorn)
├── .dockerignore      # 🧹 Excludes cache, bytecode, and Git metadata from build context
└── README.md
```

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" width="28"/> Quickstart & Installation

### <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Clipboard.png" width="22"/> Prerequisites
- **Docker** (recommended) or **Python 3.12+**

---

### Option 1: Docker (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/SubashSK777/Containerized-Web-App.git
cd Containerized-Web-App

# 2. Build the container image
docker build -t containerized-web-app:latest .

# 3. Run the container in detached mode
docker run -d -p 8000:8000 --name web-app containerized-web-app:latest

# 4. Verify container logs
docker logs web-app
```
The service is now live at `http://localhost:8000` with interactive Swagger documentation at `http://localhost:8000/docs`.

---

### Option 2: Local Python Setup

```bash
# 1. Clone and enter directory
git clone https://github.com/SubashSK777/Containerized-Web-App.git
cd Containerized-Web-App

# 2. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate      # Linux / macOS
# .\.venv\Scripts\activate     # Windows PowerShell

# 3. Install pinned dependencies
pip install -r requirements.txt

# 4. Launch the ASGI server
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Laptop.png" width="28"/> API Endpoints & Verification

### 1. Service Status (`GET /`)

```bash
curl -s http://localhost:8000/
```

**Response (`200 OK`):**
```json
{
  "status": "running",
  "service": "containerized-web-app"
}
```

<br/>

### 2. Health Check Probe (`GET /health`)

```bash
curl -s http://localhost:8000/health
```

**Response (`200 OK`):**
```json
{
  "status": "healthy"
}
```

<br/>

### 3. Container Cleanup

```bash
docker stop web-app && docker rm web-app
```

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Memo.png" width="28"/> DevOps Interview Talking Points

- **Why copy `requirements.txt` before `app.py`?** Docker builds images layer by layer and caches unchanged layers. Copying `requirements.txt` first ensures `pip install` only re-runs when dependencies change, not when application code changes.
- **Why `--no-cache-dir` in `pip install`?** Prevents `pip` from storing downloaded wheel archives inside the image layer, keeping the final image smaller.
- **Why `--host 0.0.0.0` instead of `127.0.0.1`?** Inside a container, `127.0.0.1` only accepts loopback traffic from inside the container itself; `0.0.0.0` binds to all interfaces so Docker port publishing (`-p 8000:8000`) can forward external traffic.
- **Why separate `/` and `/health`?** Load balancers and Kubernetes probes hit `/health` frequently; keeping it lightweight and decoupled from business logic ensures reliable zero-downtime rollouts.

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Hand%20gestures/Handshake.png" width="28"/> Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<br/>

<div align="center">

<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Shield.png" width="50" alt="Shield"/>

### Built for Cloud-Native Packaging, Reproducible Builds & Container Ops

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:21262d&height=100&section=footer" width="100%"/>

</div>
