#!/usr/bin/env python3
"""
Generador del campo de lilys para el sitio de Hailey.
Produce un JSON con las posiciones de las flores que el frontend consume.
"""
import json
import random
import math
from pathlib import Path

def generate_flowers(n=140, seed=42):
    random.seed(seed)
    flowers = []
    for i in range(n):
        angle = random.uniform(0, math.pi * 2)
        radius = random.uniform(0.5, 8.5)
        flowers.append({
            "id": i,
            "x": round(math.cos(angle) * radius, 3),
            "z": round(abs(math.sin(angle) * radius) + random.uniform(0.3, 2.0), 3),
            "sway": round(random.uniform(0, math.pi * 2), 3),
            "phase": round(0.012 + random.random() * 0.025, 4),
            "scale": round(0.7 + random.random() * 0.6, 2)
        })
    flowers.sort(key=lambda f: -f["z"])
    return flowers

def main():
    data = {
        "title": "Para Hailey",
        "flowers": generate_flowers(140),
        "windmill_z": 14.0,
        "meta": {
            "generated_by": "Python",
            "version": "2.0-scroll"
        }
    }
    out = Path("flowers.json")
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    print(f"Generadas {len(data['flowers'])} flores → {out}")

if __name__ == "__main__":
    main()
