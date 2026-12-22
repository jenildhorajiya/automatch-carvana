"""Deterministic decision engine. Only evidence in the synthetic dataset is used."""
from __future__ import annotations

import json
from pathlib import Path

VEHICLES = json.loads((Path(__file__).parent / 'data' / 'vehicles.json').read_text())
BY_ID = {item['id']: item for item in VEHICLES}


def monthly_payment(price: int, down_payment: int, apr: float, months: int) -> float:
    """Principal + interest only; taxes/fees/insurance are intentionally excluded."""
    if price < 0 or down_payment < 0 or apr < 0 or months <= 0:
        raise ValueError('Invalid financing input')
    principal = max(price - down_payment, 0)
    rate = apr / 1200
    if rate == 0:
        return round(principal / months, 2)
    factor = (1 + rate) ** months
    return round(principal * rate * factor / (factor - 1), 2)


def score_vehicle(vehicle: dict, budget: int, priority: str) -> tuple[int, list[str], dict]:
    price = min(1, max(0, (budget - vehicle['price']) / max(budget * .45, 1)))
    efficiency = min(1, vehicle['mpg'] / 55)
    cargo = min(1, vehicle['cargo_cuft'] / 40)
    recency = min(1, max(0, (vehicle['year'] - 2019) / 7))
    weights = {
        'fuel': (.31, .48, .12, .09),
        'space': (.28, .21, .42, .09),
        'value': (.52, .24, .14, .10),
    }[priority]
    components = (price, efficiency, cargo, recency)
    score = round(sum(a * b for a, b in zip(weights, components)) * 100)
    reasons = []
    if vehicle['mpg'] >= 38:
        reasons.append(f"{vehicle['mpg']} mpg combined estimate")
    elif vehicle['mpg'] >= 30:
        reasons.append(f"{vehicle['mpg']} mpg combined estimate")
    if vehicle['cargo_cuft'] >= 30:
        reasons.append(f"{vehicle['cargo_cuft']} cu ft cargo")
    if budget - vehicle['price'] >= 2000:
        reasons.append(f"${budget - vehicle['price']:,} below budget")
    if not reasons:
        reasons.append('Matches your hard filters')
    breakdown = dict(zip(('price_headroom', 'fuel_efficiency', 'cargo_space', 'recency'), [round(x * 100) for x in components]))
    return score, reasons[:3], breakdown


def search_inventory(max_price: int = 26000, body: str = 'SUV', min_mpg: int = 28,
                     priority: str = 'fuel', limit: int = 5) -> tuple[list[dict], int]:
    if priority not in {'fuel', 'space', 'value'}:
        raise ValueError('Unknown priority')
    if body not in {'Any', 'SUV', 'Sedan', 'Hatchback'}:
        raise ValueError('Unknown body')
    candidates = [v for v in VEHICLES if v['price'] <= max_price
                  and v['mpg'] >= min_mpg and (body == 'Any' or body == v['body'])]
    scored = []
    for item in candidates:
        score, reasons, breakdown = score_vehicle(item, max_price, priority)
        scored.append({**item, 'fit_score': score, 'reasons': reasons, 'breakdown': breakdown})
    scored.sort(key=lambda x: (-x['fit_score'], x['price'], x['id']))
    return scored[:limit], len(candidates)


def compare_tradeoffs(vehicle_ids: list[str], priority: str) -> dict:
    if not 2 <= len(vehicle_ids) <= 3 or len(set(vehicle_ids)) != len(vehicle_ids):
        raise ValueError('Compare 2 or 3 distinct vehicles')
    if any(vehicle_id not in BY_ID for vehicle_id in vehicle_ids):
        raise ValueError('Unknown vehicle')
    items = [BY_ID[i] for i in vehicle_ids]
    return {
        'cheapest': min(items, key=lambda v: v['price'])['id'],
        'highest_mpg': max(items, key=lambda v: v['mpg'])['id'],
        'most_cargo': max(items, key=lambda v: v['cargo_cuft'])['id'],
        'priority': priority,
        'candidates': [dict(id=v['id'], name=f"{v['year']} {v['make']} {v['model']}",
                            price=v['price'], mpg=v['mpg'], cargo_cuft=v['cargo_cuft']) for v in items]
    }
