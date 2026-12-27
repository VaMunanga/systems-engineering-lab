# Tickets (vertical slices, blocking edges)

1. Capped slot booking — student orders, slot cap enforced per vendor.
   Backend concept (Takudzwa): Postgres constraints + transactions to
   prevent overselling a cap under concurrency.
2. Batch message to vendor — blocked by 1. One message at cut-off:
   names + plates. Concept: scheduled jobs, idempotent sends.
3. Pickup handover + payment record — blocked by 1. Code lookup,
   cash/EcoCash recorded, named change-owed. Concept: state machine,
   audit history.
4. No-show hold and release — blocked by 3. 10-min hold, grace
   reminders, release to walk-ins, twice = out a week. Concept:
   time-based transitions, expiry jobs.
5. Friday summary + cook guidance — blocked by 3. Aggregation per
   vendor/day, frequency-based cook number. Concept: SQL aggregation,
   window functions.
6. Reliability gate scorecard — blocked by 3, 4. 18/20 correct-and-ready
   without founder intervention. Concept: event log, derived metrics.
