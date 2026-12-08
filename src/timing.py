from __future__ import annotations

import time
from collections import defaultdict
from contextlib import contextmanager
from typing import Iterator


class StageTimer:
    """Zero-dependency hierarchical wall-clock profiler for solver & validation runs."""

    def __init__(self, title: str = "RUNTIME PROFILE") -> None:
        self.title = title
        self.t0 = time.perf_counter()
        self.totals: dict[str, float] = defaultdict(float)
        self.counts: dict[str, int] = defaultdict(int)
        self.order: list[str] = []
        self.notes: list[str] = []

    @contextmanager
    def stage(self, name: str) -> Iterator[None]:
        if name not in self.order:
            self.order.append(name)
        s = time.perf_counter()
        try:
            yield
        finally:
            self.totals[name] += time.perf_counter() - s
            self.counts[name] += 1

    def add_time(self, name: str, dt: float, count: int = 1) -> None:
        if name not in self.order:
            self.order.append(name)
        self.totals[name] += dt
        self.counts[name] += count

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    def report(self) -> None:
        wall = max(time.perf_counter() - self.t0, 1e-9)
        print("\n" + "=" * 86)
        print(f"{self.title}  (Total Wall Time: {wall:.2f}s)")
        print("=" * 86)
        print(f"  {'Stage':<42} {'Time':>9} {'% Wall':>8} {'Calls':>8} {'Avg':>10}")
        print("  " + "-" * 81)
        for name in self.order:
            dt = self.totals[name]
            cnt = self.counts[name]
            pct = (dt / wall) * 100.0
            avg_ms = (dt / max(cnt, 1)) * 1000.0
            avg_s = f"{avg_ms:7.2f}ms" if avg_ms < 1000.0 else f"{avg_ms / 1000.0:8.2f}s"
            print(f"  {name:<42} {dt:8.2f}s {pct:7.1f}% {cnt:8,d} {avg_s:>10}")
        for msg in self.notes:
            print(f"  * {msg}")
        print("=" * 86)