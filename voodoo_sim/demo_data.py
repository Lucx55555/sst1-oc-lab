"""Dados de demonstração para facilitar a avaliação acadêmica do projeto.

Os registros são calculados pelo próprio modelo do simulador. Não representam
medições históricas feitas em uma placa física.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from sqlalchemy import func, select
from sqlalchemy.engine import Engine

from .db import (
    BenchmarkHistory,
    OverclockProfile,
    initialize_database,
    session_scope,
)
from .engine import SimulationConfig, estimate_operating_point, run_benchmark


PROFILE_SCENARIOS = [
    {
        "name": "Configuração original",
        "core": 50,
        "memory": 50,
        "vcore": 2.50,
        "ambient": 25.0,
        "cooling": "Passiva",
    },
    {
        "name": "Ajuste conservador",
        "core": 53,
        "memory": 52,
        "vcore": 2.55,
        "ambient": 25.0,
        "cooling": "Passiva",
    },
    {
        "name": "Overclock moderado",
        "core": 57,
        "memory": 55,
        "vcore": 2.65,
        "ambient": 25.0,
        "cooling": "Fluxo de ar moderado",
    },
    {
        "name": "Overclock com ventilação",
        "core": 60,
        "memory": 58,
        "vcore": 2.70,
        "ambient": 26.0,
        "cooling": "Ventilação forte",
    },
    {
        "name": "Limite experimental",
        "core": 65,
        "memory": 60,
        "vcore": 2.80,
        "ambient": 27.0,
        "cooling": "Ventilação forte",
    },
]

# Seeds foram escolhidas para que o histórico de demonstração contenha resultados
# concluídos e falhas simuladas, sem depender da aleatoriedade de cada abertura.
BENCHMARK_SCENARIOS = [
    # dias atrás, core, memória, tensão, ambiente, refrigeração, resolução, carga, seed
    (12, 50, 50, 2.50, 25.0, "Passiva", "640x480", "Equilibrada", 0),
    (11, 52, 50, 2.50, 25.0, "Passiva", "640x480", "Equilibrada", 0),
    (10, 53, 52, 2.55, 25.0, "Passiva", "640x480", "Equilibrada", 0),
    (9, 55, 52, 2.60, 24.0, "Fluxo de ar moderado", "640x480", "Leve", 0),
    (8, 57, 55, 2.65, 25.0, "Fluxo de ar moderado", "640x480", "Equilibrada", 14),
    (7, 57, 55, 2.65, 25.0, "Fluxo de ar moderado", "640x480", "Equilibrada", 0),
    (6, 60, 58, 2.70, 26.0, "Ventilação forte", "640x480", "Equilibrada", 1),
    (5, 60, 58, 2.70, 26.0, "Ventilação forte", "640x480", "Equilibrada", 0),
    (4, 62, 60, 2.70, 26.0, "Ventilação forte", "800x600", "Pesada", 1),
    (3, 62, 60, 2.70, 26.0, "Ventilação forte", "640x480", "Equilibrada", 0),
    (2, 65, 60, 2.80, 27.0, "Ventilação forte", "640x480", "Pesada", 1),
    (1, 70, 65, 2.70, 30.0, "Passiva", "640x480", "Pesada", 0),
    (0, 55, 52, 2.60, 24.0, "Fluxo de ar moderado", "640x480", "Equilibrada", 0),
]


def seed_demo_data(engine: Engine | None = None) -> dict[str, int]:
    """Populate empty demo tables once; existing user data is never overwritten."""
    db_engine = initialize_database(engine)
    inserted = {"profiles": 0, "benchmarks": 0}
    now = datetime.now(timezone.utc)

    with session_scope(db_engine) as session:
        profile_count = session.scalar(select(func.count()).select_from(OverclockProfile)) or 0
        if profile_count == 0:
            for scenario in PROFILE_SCENARIOS:
                config = SimulationConfig(
                    core_clock_mhz=scenario["core"],
                    memory_clock_mhz=scenario["memory"],
                    vcore_v=scenario["vcore"],
                    ambient_temp_c=scenario["ambient"],
                    cooling_mode=scenario["cooling"],
                )
                point = estimate_operating_point(config)
                session.add(
                    OverclockProfile(
                        name=scenario["name"],
                        core_clock_mhz=config.core_clock_mhz,
                        memory_clock_mhz=config.memory_clock_mhz,
                        vcore_v=config.vcore_v,
                        ambient_temp_c=config.ambient_temp_c,
                        cooling_mode=config.cooling_mode,
                        is_stable=(point.estimated_crash_probability <= 0.05 and point.steady_state_temp_c < 68.0),
                        stability_risk=point.estimated_crash_probability,
                        created_at_utc=now - timedelta(days=14),
                    )
                )
                inserted["profiles"] += 1

        benchmark_count = session.scalar(select(func.count()).select_from(BenchmarkHistory)) or 0
        if benchmark_count == 0:
            for index, scenario in enumerate(BENCHMARK_SCENARIOS):
                (
                    days_ago,
                    core,
                    memory,
                    vcore,
                    ambient,
                    cooling,
                    resolution,
                    workload,
                    seed,
                ) = scenario
                width, height = (int(value) for value in resolution.split("x"))
                config = SimulationConfig(
                    core_clock_mhz=core,
                    memory_clock_mhz=memory,
                    vcore_v=vcore,
                    ambient_temp_c=ambient,
                    cooling_mode=cooling,
                    resolution=(width, height),
                    workload=workload,
                )
                result = run_benchmark(config, seed=seed)
                point = result.operating_point
                session.add(
                    BenchmarkHistory(
                        created_at_utc=now - timedelta(days=days_ago, hours=(index * 3) % 12),
                        core_clock_mhz=core,
                        memory_clock_mhz=memory,
                        vcore_v=vcore,
                        ambient_temp_c=ambient,
                        cooling_mode=cooling,
                        resolution=resolution,
                        workload=workload,
                        score=None if result.crashed else point.performance_score,
                        fps_estimate=point.estimated_fps,
                        temp_peak_c=point.peak_temp_c,
                        temp_steady_c=point.steady_state_temp_c,
                        estimated_power_w=point.estimated_power_w,
                        crash_probability=point.estimated_crash_probability,
                        status=result.status,
                    )
                )
                inserted["benchmarks"] += 1

    return inserted
