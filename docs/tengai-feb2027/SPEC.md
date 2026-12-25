# Tengai February 2027 vendor system — spec

Decisions from Takudzwa, 25 Dec 2026 (grill rounds 1–2). Tengai core
source stays private; this spec records operating design and backend
learning tickets only.

## Problem
Demand is proven (pilot: repeat buyers, fans), supply reliability is not.
Vendor said Tengai added pressure: online orders plus walk-ins at once.
Design test for every feature: does it remove pressure from the vendor?

## Principles
- Optimise vendor finish time and take-home, not app usage.
- Vendor never operates a phone during service.
- Cook-quantity guidance from order volume/frequency is core value.
- Tengai never touches money in February; 5% only on collected orders
  after free-trial opt-in. 18/20 reliability gate before expansion.

## Vendor system
- Tina (alone, on site ~11:00): hard cap 5 Tengai plates for first 5
  services, 11:30 cut-off, one batch message (names + plates).
- Mels (assistant-backed, arrives ~12:00 by car): starting cap 10,
  assistant hands Tengai plates first by code.
- Pickup slots 12:00 and 12:15; collision with walk-in peak accepted,
  mitigated by 30-second handover (plate ready, name, code, pay, gone).
- Pay at pickup: cash or EcoCash direct to vendor; confirmation shown
  at handover. No change float; named change-owed list only.
- No-show: 10-minute hold incl. ~5-min grace with reminders, then
  release to walk-ins; twice = out for a week.
- Friday summary: orders, finish time, take-home, next week's cook
  guidance per day from actual frequency.
- Trial kill: vendor finishing later because of Tengai -> pause and fix.
- Ops math: cap = capacity - expected walk-ins - buffer; unclaimed
  slots release; measure plates/day, rush window, service vs handover
  time, no-show rate, cash/EcoCash split in first 5 services.

## Out of scope (Feb)
Prepayment, EcoCash integration, Tengai holding money, vendor dashboard,
phone operation during service.
