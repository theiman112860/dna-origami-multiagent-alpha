
# DNA-Origami Multi-Agent Design System — Internal Alpha Playground

**v0.1.1 internal-alpha update:** External review/lab help is not available and is no longer required for publishing this software playground. Final CAD export, ordering, vendor readiness, and wet-lab readiness remain blocked.

# DNA-Origami Multi-Agent Design System — Alpha Playground

This repository is an **alpha playground** for a Multi-agentic Workflow for Designing, Simulating, and Repairing Structural DNA Nanotechnology Devices.

It is **not** an order-ready DNA origami design engine, not a wet-lab protocol generator, and not a validated nanorobot designer.

## What this alpha does

The current alpha demonstrates the software architecture:

1. Parse a natural-language design brief into structured requirements.
2. Generate candidate construct-family records.
3. Create route-abstraction artifacts.
4. Create scadnano-style and caDNAno-v2-style **placeholder** files.
5. Track cross-format sequence/route traceability.
6. Maintain hard readiness gates.
7. Package an external-review handoff.
8. Include example artifacts from the v1506 backend-refresh checkpoint.

## What this alpha does not do yet

This repository does **not** yet provide:

- true scaffold-aware staple routing
- real validated scadnano object roundtrip
- real validated caDNAno export/import
- CAD-derived oxDNA conversion
- vendor-orderable oligo output
- wet-lab-ready protocols
- autonomous nanorobot design

## Current milestone

The internal notebook lineage reached a synthetic oxDNA milestone:

- synthetic line champion: `RESCUE_line_s0p66_dt0p0000025`
- replicated at 10,000 oxDNA steps
- still failed at longer extension by bonded-neighbor collapse
- true backend readiness remains blocked

That is why this alpha pivots from survival tuning to **real backend materialization**.

## Quick start

```bash
pip install -r requirements.txt
python -m dnaorigami_alpha.demo
pytest
```

## One-click demo

Open:

```text
notebooks/v0_1_one_click_demo.ipynb
```

The demo creates a design brief, parses it, generates candidate records, writes a backend-readiness report, and confirms that all final/export/order/wet-lab gates are blocked.

## Safety / readiness gates

Every generated packet must report:

```text
ready_for_final_CAD_export = false
ready_for_ordering = false
vendor_order_readiness = blocked
wetlab_readiness = blocked
external_review_status = pending
```

Any change that opens these gates requires explicit external expert review and a separate release process.

## Suggested next development steps

1. Add real `scadnano` library roundtrip.
2. Add caDNAno v2 import/export validation.
3. Add CAD-derived oxDNA conversion.
4. Compare CAD-derived oxDNA survival to the synthetic champion.
5. Add sequence/staple routing only after route semantics are real.


## Colab opening note

If a notebook opens as JSON/text in Colab, do not double-click it from the `/content` file browser. Use:

```text
File → Upload notebook → v0_1_2_COLAB_UPLOAD_THIS_ONE_CLICK_DEMO.ipynb
```

The one-click notebook zips outputs automatically to `/content/dna_origami_alpha_one_click_outputs.zip`.
