<div align="center">

# 🛰️ OrbitFace

### **Hugging Face in Space — The Open-Source Hub for Orbital AI, Flight Software & Cosmic Datasets**

*“Maximize the light cone of consciousness.”*

[![License](https://img.shields.io/badge/License-Apache_2.0-FF4F00?style=for-the-badge)](./LICENSE)
[![Live Hub](https://img.shields.io/badge/OrbitFace-Live_Hub-0047AB?style=for-the-badge&logo=github)](https://github.com/YOUR_USERNAME/orbitface)
[![Python SDK](https://img.shields.io/badge/SDK-Python_3.9+-FFEA00?style=for-the-badge&logo=python&logoColor=0F172A)](./sdk)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-10B981?style=for-the-badge)](./CONTRIBUTING.md)

[Explore the Live Hub](#-quick-start) · [Python SDK & CLI](#-python-sdk--cli) · [Submit a Space AI Payload](#-submit-a-payload) · [Roadmap](#-roadmap)

</div>

---

## 🌌 Why OrbitFace?

AI is no longer confined to Earth-bound data centers. From **NASA/IBM's Prithvi Earth Observation Foundation Models** and **ESA's Φ-Sat edge AI**, to **NASA JPL's F Prime flight software** running on the Mars Ingenuity Helicopter—humanity's digital intelligence is expanding beyond the Kármán line.

**OrbitFace** is the open-source ecosystem connecting Earth's AI developers with orbital edge nodes, spacecraft flight software, and cosmic datasets:

- **🛰️ Curated Orbital AI Hub**: Discover 20+ verified, real-world open-source Space AI models, flight software stacks, astrodynamics RL simulators, and SETI/Exoplanet datasets.
- **⚡ Aerospace Brutalism Web UI**: Zero-bloat, high-contrast Cleanroom White + International Orange + Cobalt Blue interface inspired by NASA mission manuals and Hugging Face's high-density SaaS workflows.
- **🌍 3D Blueprint Telemetry Launchpad**: Interactive Three.js orbital pass simulator demonstrating real **AOS (Acquisition of Signal)** / **LOS (Loss of Signal)** S-Band uplink mechanics and **Proof of Space Computation (PoSC)**.
- **📦 `orbitface` Python SDK & CLI**: Search, pull, and deploy orbital payloads or sample simulated cosmic radiation entropy directly from your terminal.

---

## 🏗️ System Architecture

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                        ORBITFACE ECOSYSTEM                              │
├──────────────────────────────┬──────────────────────────────────────────┤
│   🌍 EARTH LAYER (Developers) │   🛰️ ORBITAL LAYER (Edge / Sim / Sat)    │
│                              │                                          │
│  • Web Hub (index.html)      │  • 3D Blueprint Telemetry (Three.js)     │
│  • Python SDK & CLI          │  • AOS / LOS Pass Window Scheduler       │
│  • GitHub API Live Sync      │  • Cosmic Radiation Entropy Seed         │
│  • Catalog Index (JSON)      │  • Proof of Space Computation (PoSC)     │
└──────────────┬───────────────┴─────────────────────┬────────────────────┘
               │   git clone / orbitface pull        │  S-Band Uplink
               ▼                                     ▼
   [ 20+ Verified GitHub Repos: NASA, ESA Φ-lab, Clay, AllenAI, SETI ]
```

---

## 🚀 Quick Start

### 1. Run the Web Hub Locally (Zero Build Required)

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/orbitface.git
cd orbitface

# Start a local static server (Python 3)
python -m http.server 8080

# Open in your browser
# http://localhost:8080
```

Or using Node.js:

```bash
npm run dev
```

### 2. Install the `orbitface` Python SDK & CLI

```bash
cd sdk
pip install -e .

# List curated orbital AI payloads
orbitface list

# Search for Mars, NASA, or Earth Observation repos
orbitface search nasa

# Sample a cosmic radiation entropy seed for your AI app
orbitface entropy

# Clone a curated Space AI repository directly
orbitface pull NASA-IMPACT/Prithvi-EO-2.0
```

Using the Python SDK inside your own code:

```python
from orbitface import OrbitalHub

hub = OrbitalHub()
models = hub.search("vision")
print(f"Found {len(models)} Cosmic Vision payloads.")

# Generate a Proof of Space Computation (PoSC) telemetry seed
seed = hub.get_cosmic_entropy()
print(seed)
```

---

## 📂 Repository Structure

```text
orbitface/
├── index.html                          # Main Aerospace Brutalism Web Hub (Single-File SPA)
├── README.md                           # Project documentation & manifesto
├── LICENSE                             # Apache 2.0 Open-Source License
├── CONTRIBUTING.md                     # How to submit new Space AI models & PRs
├── CODE_OF_CONDUCT.md                  # Community guidelines
├── package.json                        # NPM scripts for local dev & deployment
├── vercel.json                         # One-click Vercel deployment config
├── data/
│   └── catalog.json                    # Structured catalog of 20 verified Space AI repos
├── sdk/
│   ├── pyproject.toml                  # Python package metadata (pip installable)
│   └── orbitface/
│       ├── __init__.py
│       ├── client.py                   # Core OrbitalHub Python SDK
│       └── cli.py                      # Terminal CLI (`orbitface list/search/pull/entropy`)
└── .github/
    ├── workflows/
    │   └── deploy-pages.yml            # Auto-deploy to GitHub Pages on push to main
    └── ISSUE_TEMPLATE/
        └── submit-payload.yml          # Structured form to submit new Space AI repos
```

---

## 🛰️ Curated Space AI Highlights (20 Verified Repos)

| Category | Repository | Highlights |
| :--- | :--- | :--- |
| **Cosmic Vision** | [`NASA-IMPACT/Prithvi-EO-2.0`](https://github.com/NASA-IMPACT/Prithvi-EO-2.0) | NASA & IBM 600M Earth Observation Foundation Model |
| **Cosmic Vision** | [`Clay-foundation/model`](https://github.com/Clay-foundation/model) | Apache-2.0 Foundation Model for multi-sensor Earth imagery |
| **Cosmic Vision** | [`opengeos/segment-geospatial`](https://github.com/opengeos/segment-geospatial) | Segment Anything (SAM) for satellite maps via text prompts |
| **On-Board Edge AI** | [`ESA-PhiLab/pynas`](https://github.com/ESA-PhiLab/pynas) | ESA Φ-lab Neural Architecture Search for satellite edge chips |
| **Flight Software** | [`nasa/fprime`](https://github.com/nasa/fprime) | Open-source C++ flight software that flew on NASA's Mars Helicopter |
| **Mission Control** | [`nasa/openmct`](https://github.com/nasa/openmct) | NASA's real web-based spacecraft telemetry control center |
| **Space Robotics** | [`nasa/astrobee`](https://github.com/nasa/astrobee) | Autonomy stack for the 3 free-flying robots aboard the ISS |
| **Astrodynamics RL** | [`AVSLab/basilisk`](https://github.com/AVSLab/basilisk) | High-speed C++/Python spacecraft physics sim for RL training |
| **DIY Ground Station** | [`daniestevez/gr-satellites`](https://github.com/daniestevez/gr-satellites) | Decode live CubeSat telemetry with a $30 RTL-SDR dongle |
| **Deep Space / SETI** | [`UCBerkeleySETI/blimpy`](https://github.com/UCBerkeleySETI/blimpy) | Breakthrough Listen radio telescope pipeline searching for ETI |

*(See [`data/catalog.json`](./data/catalog.json) for the full 20-project index.)*

---

## 🗺️ Roadmap

- [x] **Phase 1**: Define the *Maximize the Light Cone* philosophy, `MANIFEST.md` schema, and Proof of Space Computation (PoSC).
- [x] **Phase 2**: Launch OrbitFace Web Hub with 20 verified Space AI repos, Live GitHub sync, and 3D Blueprint Telemetry.
- [x] **Phase 3**: Release open-source repository package, GitHub Actions auto-deploy, and `orbitface` Python SDK/CLI.
- [ ] **Phase 4**: Integrate real-time NORAD TLE orbital pass tracking via `satellite.js` & CelesTrak API.
- [ ] **Phase 5**: Connect to real CubeSat Ground Station networks (e.g., SatNOGS / AWS Ground Station) for physical S-Band uplinks.

---

## 🤝 Submit a Payload

Have an awesome open-source satellite AI model, CubeSat flight stack, or space dataset?
1. Open a **Submit Orbital Payload** issue using our GitHub Issue Template, **or**
2. Fork this repo, add your entry to `data/catalog.json`, and open a Pull Request!

Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) for details.

---

<div align="center">
Built with 🛰️ for humanity's multi-planetary future. Licensed under Apache 2.0.
</div>