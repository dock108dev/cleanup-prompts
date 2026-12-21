# Predict SSOT review pilot

An accepted SportsGameOdds sportsbook reference price change or withdrawal updates a specific offer on Predict's Dashboard and Follow surfaces. The open game in Data reads the same current offer revision, and a historical link reopens the exact saved revision. This is the first exercise of the [full SSOT review playbook](ssot-review.md).

**Prompt provenance.** The linked checkout inspected during review was based on `8bfc4e3442a5e439edcf34d97a34a69c23e5747b` with local routing, catalog and validator edits plus both unpublished guides and pilots. Published main at that revision lacked those additions. No run-time prompt digest was retained, so the exact historical bytes remain unverified. The target revision below identifies Predict separately.

## Expected behavior

Use a seeded NBA spread with an existing native offer. Change the sportsbook reference and observe the exact offer's newly calculated fair odds and EV. Withdraw the relevant reference and confirm that live EV clears and the dated prior value remains identifiable. A library or API read on its own cannot establish what either surface showed.

## Authority and the two-way walk

| Boundary | Implementation and evidence |
| --- | --- |
| Intake | `browser_tests/test_sgo_dashboard_delivery.py` parses a replayed provider page then passes `receipt_sha256`, `received_at`, the normalized records, and the source frames into `DatabaseIngressSink.prepare`. |
| Authoritative write | `app/collection/current_database.py` applies admitted reference changes and calls `app/storage/native_trading_sgo_publication.py`. It passes the exact receipt digest to `native_trading.publish`, which binds affected input revisions to the `sgo_delivery` witness on the committed snapshot. `native_trading_offer.snapshot_id` selects the current snapshot. |
| Delivery | `app/dashboard/research_api.py` exposes the Dashboard, scoped Dashboard live, Follow liquidity, and Data reads. The replay asserts that read packets schedule no calculations or provider calls. |
| Screen and reverse lookup | The browser check reads `(market_id, pull_id, offer_id, revision)` from Dashboard and Follow, then compares the exact revision and values with Data and the committed SQL record. After restoration advances the current revision, Data still opens the withdrawn version at its saved link. |

## Observed replay

On December 8, 2026 Eastern time, the existing test passed twice against the normal web routes, Chromium at 390 px for current Dashboard and Follow, and disposable PostgreSQL 16. The candidate was Predict commit `5e4061c37aeb56b290c3f5bc43b6212fa0626e0a` with pre-existing local changes, including shared Dashboard code. The provider response and native offer came from fixtures.

The second run retained each receipt, the exact SQL snapshot and input revision witnesses, per-stage ingress metrics, and the first matching browser frames. These are elapsed times from fixture receipt. The SQL stage times use the server's monotonic clock. The receipt-to-frame joins use timestamped observations on the same local host. A frame below the viewport is a browser update witness with screen visibility still open.

| Boundary | Price change | Withdrawal |
| --- | ---: | ---: |
| Receipt to SQL commit | 778.4 ms | 837.9 ms |
| Dashboard publication phase inside the write | 714.7 ms | 786.7 ms |
| SQL lock wait inside the write | 0.5 ms | 0.3 ms |
| Commit to Dashboard frame | 73.3 ms | 40.7 ms |
| Receipt to Dashboard frame | 851.7 ms visible | 878.6 ms below viewport |
| Commit to visible Follow frame | 88.4 ms | 78.0 ms |
| Receipt to visible Follow frame | 866.8 ms | 915.9 ms |

Both surfaces showed the updated calculated value. After withdrawal, Follow showed that the exact sportsbook reference and fair odds were unavailable. The Dashboard row retained the dated last calculation below the viewport.

### Reproduce the browser replay

From the Predict repository with its browser dependencies installed, use the target's disposable database harness. Select an unused output directory and the local PostgreSQL 16 `pg_config` path.

```sh
PYTEST_ADDOPTS=--capture=tee-sys .venv/bin/python scripts/ci/postgres.py \
  --pg-config /path/to/postgresql-16/bin/pg_config \
  --report-dir test-results/ssot-review-pilot-replay \
  --tests browser_tests/test_sgo_dashboard_delivery.py::SGODashboardDelivery::test_accepted_sgo_price_and_withdrawal_paint_in_dashboard_and_follow
```

The normal replay emits timings and viewport observations as `sgo_frames`. The detailed run used an additional local read-only observer. The command above exercises the normal replay only. The table summarizes historical measurements and requires no private records to interpret.

## Coverage decisions

| Proof | Status and follow-through |
| --- | --- |
| Process identity | **Unverified.** `app/collection/sportsgameodds_worker.py` records `pull_id`, `attempt_id`, and `receipt_sha256` in the collection trace. The fixture enters downstream of that worker and establishes the receipt-to-offer join. Verify that the existing pull and attempt identities give a durable join through retries, committed snapshots, and readers before adding an identifier. |
| Data lineage | **Unverified end to end.** The fixture proves receipt-to-snapshot and snapshot-to-screen version selection. It retains the admitted reference change and native book revision witnesses. Full proof still needs the complete exact calculation inputs, rule/configuration revision, and producing process. |
| Timing | **Unverified end to end.** Receipt-to-commit and commit-to-frame are measured. Scheduler, provider HTTP, and API elapsed time remain open. Dashboard's withdrawal was below the viewport, so its first visible withdrawal is still open. |
| Additional branches | The replay exercises an unchanged reconfirmation under read contention, price change, withdrawal, restoration, and historical reopen. Run producer retry, restart, and Stop with durable identities and terminal evidence before closing this workflow. |

### Seed the data register

| Data | Authority and version witness | Consumers and open checks |
| --- | --- | --- |
| Provider receipt | Collector and source-retention path, keyed by receipt digest | Reference admission. Verify the durable pull-to-receipt join and retention when original bytes are unavailable. |
| Normalized reference and native book | Admitted reference facts and native book evidence. The stored snapshot names the changed reference revisions and native book state revision | Offer valuation. Prove every input version used and the configuration in effect. |
| Current offer and saved revision | `native_trading_offer.snapshot_id` selects an immutable `native_trading_snapshot` | Dashboard, Follow, and Data. Prove the consuming read selects the expected version and the saved link still resolves under the supported retention policy. |

Return to this journey after closing its identity and timing gaps. Reconcile remaining flows with the target’s current route, collector and schema inventories.
