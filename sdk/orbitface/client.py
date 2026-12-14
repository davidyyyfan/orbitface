"""Core client for querying the OrbitFace catalog and generating PoSC telemetry."""

import hashlib
import json
import random
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional


class OrbitalHub:
    """Client interface to browse, search, and pull curated Space AI payloads."""

    def __init__(self, catalog_path: Optional[str] = None):
        if catalog_path:
            self.catalog_path = Path(catalog_path)
        else:
            # Default: look for ../../data/catalog.json relative to sdk/orbitface/client.py
            self.catalog_path = Path(__file__).resolve().parents[2] / "data" / "catalog.json"
        self.catalog = self._load_catalog()

    def _load_catalog(self) -> List[Dict]:
        """Load the curated Space AI catalog from disk."""
        try:
            if self.catalog_path.exists():
                with open(self.catalog_path, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception as exc:
            print(f"[OrbitFace Warning] Could not load catalog: {exc}")
        return []

    def list_payloads(self, payload_type: Optional[str] = None) -> List[Dict]:
        """Return all payloads, optionally filtered by type (model/dataset/space)."""
        if not payload_type:
            return self.catalog
        return [item for item in self.catalog if item.get("type") == payload_type.lower()]

    def search(self, query: str) -> List[Dict]:
        """Search payloads by keyword across org, name, task, and summary."""
        q = query.strip().lower()
        results = []
        for item in self.catalog:
            haystack = " ".join([
                str(item.get("org", "")),
                str(item.get("name", "")),
                str(item.get("task", "")),
                str(item.get("summary", "")),
            ]).lower()
            if q in haystack:
                results.append(item)
        return results

    def get_cosmic_entropy(self, node: str = "LEO-NODE-04") -> Dict:
        """Generate a simulated Proof of Space Computation (PoSC) radiation seed."""
        timestamp = int(time.time())
        rad_flux = round(1.10 + random.uniform(0.01, 0.48), 3)
        lat = round(random.uniform(-51.6, 51.6), 2)
        lng = round(random.uniform(-180.0, 180.0), 2)
        raw_sig = f"{node}:{timestamp}:{rad_flux}:{lat}:{lng}".encode("utf-8")
        posc_hash = "0x" + hashlib.sha256(raw_sig).hexdigest()[:16]
        return {
            "node": node,
            "timestamp_utc": timestamp,
            "sub_satellite_coord": {"lat": lat, "lng": lng},
            "cosmic_rad_uSv_h": rad_flux,
            "posc_signature": posc_hash,
        }

    def pull(self, repo_query: str) -> bool:
        """Clone a matching Space AI GitHub repository to the current directory."""
        matches = self.search(repo_query)
        if not matches:
            print(f"[OrbitFace] No payload found matching '{repo_query}'.")
            return False

        target = matches[0]
        github_url = target.get("github")
        if not github_url:
            print(f"[OrbitFace] Payload '{target['name']}' has no GitHub URL.")
            return False

        clone_url = github_url if github_url.endswith(".git") else f"{github_url}.git"
        print(f"[OrbitFace] Downlinking {target['org']}/{target['name']} from {clone_url}...")
        try:
            subprocess.run(["git", "clone", clone_url], check=True)
            print("[OrbitFace] Downlink complete!")
            return True
        except FileNotFoundError:
            print("[OrbitFace Error] 'git' is not installed on your PATH.")
            return False
        except subprocess.CalledProcessError as exc:
            print(f"[OrbitFace Error] git clone failed with exit code {exc.returncode}.")
            return False
