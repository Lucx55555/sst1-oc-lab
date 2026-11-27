from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from voodoo_sim.demo_data import seed_demo_data  # noqa: E402


if __name__ == "__main__":
    result = seed_demo_data()
    print("Banco de dados verificado.")
    print(f"Perfis adicionados: {result['profiles']}")
    print(f"Benchmarks adicionados: {result['benchmarks']}")
    print(f"Arquivo: {PROJECT_ROOT / 'data' / 'voodoo_sim.db'}")
