"""Illustrative methods, not calibrated forecasts or security advice."""
from math import isfinite

def unit(x):
    if not isfinite(x) or not 0 <= x <= 1: raise ValueError('expected score in [0,1]')
    return x

def cyber_priority(exposure, impact, control_gap, fit):
    """Transparent heuristic; does not predict breach probability or actual demand."""
    return round(100 * (.30*unit(exposure)+.30*unit(impact)+.25*unit(control_gap)+.15*unit(fit)), 2)

def allocate_revenue(total, weights):
    """Allocate an explicitly scoped total into mutually exclusive buckets."""
    if not isfinite(total) or total < 0 or not weights: raise ValueError('invalid total or weights')
    if any(not isfinite(v) or v < 0 for v in weights.values()): raise ValueError('invalid weights')
    if abs(sum(weights.values())-1)>1e-9: raise ValueError('weights must sum to 1')
    return {k:total*v for k,v in weights.items()}

def independent_crosscut(total, vertical, service, geography):
    """Experimental independence assumption; never treat as reported intersections."""
    for weights in (vertical,service,geography): allocate_revenue(total,weights)
    return [{'vertical':v,'service':s,'geography':g,'revenue_usd_m':total*vw*sw*gw,
             'classification':'estimated', 'method':'independence_baseline'}
            for v,vw in vertical.items() for s,sw in service.items() for g,gw in geography.items()]
