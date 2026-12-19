# Revisions

## 2026-12-19 initial prototype
- Change: choose white cargo van; create shared geometry and A4 net.
- Preserve: Eeco silhouette, front/rear styling, symmetric wheel positions.
- Geometry impact: initial geometry only; no global rules changed.
- Scope: vehicle only.

## 2026-12-19 realistic texture revision
- Problem: user approved base geometry but requested more realistic adult-oriented texture only.
- Change: shaded white paint, pressed panel highlights, glass reflection/cabin hints, tread/steel rim detail, lamp reflectors and bumper finish. Added separate `make_eeco_realistic.py` to preserve the base generator.
- Preserve: vehicle profile, all model dimensions and landmarks, A4 layout, floor, cut lines, fold lines, glue tabs; no new physical parts.
- Geometry impact: none. PDF comparison found 173 matching structural straight-line strokes (same coordinates, colors, widths and dash patterns), same A4 page box; no missing/added structural strokes under the comparison filter.
- Scope: vehicle only; no general rules changed.
