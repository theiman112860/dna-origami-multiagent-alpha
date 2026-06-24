# Internal alpha review track

External expert review and lab help are not available for this project at this stage.

Therefore, GitHub alpha release no longer depends on external review. Instead, v0.1.1 uses:

- internal alpha self-tests
- explicit limitations
- blocked final/export/order/wet-lab gates
- optional community feedback after publication

This change does **not** make the system order-ready or wet-lab-ready.

## Gates that remain blocked

```text
ready_for_final_CAD_export = false
ready_for_ordering = false
vendor_order_readiness = blocked
wetlab_readiness = blocked
```

## Gates that changed

```text
external_review_status = not_available
review_mode = internal_alpha_selftest
external_review_required_for_alpha = false
```

## Why this is acceptable

The GitHub alpha is a software playground, not a biological product.
It can be published for architecture/demo feedback without claiming validated DNA-origami design capability.
