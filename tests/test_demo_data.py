from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from voodoo_sim.demo_data import seed_demo_data
from voodoo_sim.db import list_benchmarks, list_profiles


def test_demo_database_is_populated_once_and_has_both_outcomes():
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        future=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    first_run = seed_demo_data(engine)
    second_run = seed_demo_data(engine)

    profiles = list_profiles(engine)
    benchmarks = list_benchmarks(limit=100, engine=engine)

    assert first_run == {"profiles": 5, "benchmarks": 13}
    assert second_run == {"profiles": 0, "benchmarks": 0}
    assert len(profiles) == 5
    assert len(benchmarks) == 13
    assert {row.status for row in benchmarks} == {"Concluído", "Crash simulado"}
