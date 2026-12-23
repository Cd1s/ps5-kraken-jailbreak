# Probe accuracy tracker

`probe_tracker.py` turns host beacon logs into a persistent attempt history and
a self-contained HTML graph. It tracks four resolved outcomes plus aborted
attempts:

| Outcome | Meaning |
|---|---|
| **hit** | probe completed with `verifyOk=1` and `rootFinal=1` / `CODEEXEC=1` |
| **tail_miss** | fd-table tail page was not reclaimed (`P756F ready=0`, `tail page missed`) |
| **fd_miss** | tail page found, but live fd-table target was missed (`hit=-1`, `tail hit but fd-table target missed`) |
| **other** | browser/calibration/GC/other failure before or outside the probe result |
| **aborted** | attempt ended without a probe outcome (reload, close, host restart) |

Overall and per-revision rates use **resolved** attempts (`hit + tail_miss +
fd_miss + other`) as the denominator; aborted attempts are shown separately.

## Files

- `probe_tracker.py` — parser, live sink, SVG/HTML renderer and CLI.
- `probe_history.jsonl` — append-only attempt history (seeded from both
  `galberik-userland/host.log` and Kraken `host.log`, then extended live by
  `host.py`).
- `probe_tracker.html` — full standalone report (timeline, cumulative hit-rate
  graph, per-revision table).
- `assets/probe-progression.svg` — compact README-friendly progression
  infographic (outcome mix by era and hit-rate progression).
- `probe_stats.json` — compact machine-readable summary (generated on demand).

## While host.py is running

`host.py` calls the tracker for every `/beacon/*` POST and appends completed
attempts to `probe_history.jsonl`. Open:

- `https://<host-ip>/probe/tracker` — full self-contained HTML report with
  timeline, cumulative hit-rate graph and per-revision table.
- `https://<host-ip>/probe/progression.svg` — compact SVG infographic suitable
  for embedding (same style as `assets/probe-progression.svg`).
- `https://<host-ip>/probe/stats.json` — compact JSON summary.

No external packages or CDN are required.

## Offline / after the fact

To include both the older development log and the current Kraken log (oldest
first):

```sh
python3 probe_tracker.py --import-log --replace \
    --log ../galberik-userland/host.log \
    --log host.log \
    --history probe_history.jsonl --report probe_tracker.html \
    --svg assets/probe-progression.svg --json probe_stats.json --compact-json
```

`--log` can be repeated in chronological order; each log gets stable attempt
IDs so re-importing does not duplicate records. Older exploratory probes
(P184–P671) are counted in the timeline/overall stats and collapsed into one
"early research" revision row; P672+ probe versions and probe757 modifications
appear as individual revisions.

Omit `--replace` to append only new attempts from `host.log`. The importer
identifies attempts by their outcome/`P756`/`P1410` metadata, smart-close
style, and probe-file SHA-256, and never rewrites existing history records.

## Probe revisions and modifications

Every attempt records the probe family (`payload.probe757.js` /
`payload.probe1410.js`), the P756/P1410 metadata (`pages`, `splitFree`,
`lateSplit`, `drain*`, `maxTail`, `retryB`, etc.), whether smart appcache fd
detection was present, and the SHA-256 of the active probe file when served by
`host.py`.

The report segments attempts chronologically into `r1`, `r2`, … and appends a
new revision (and a dashed change marker + note) whenever:

- `P756`/`P1410` metadata changes,
- smart appcache fd detection appears/disappears, or
- the probe JS file SHA-256 changes even if its metadata stayed identical.

Old revision statistics are preserved; new attempts are appended to the new
revision. For historical attempts imported from `host.log`, the latest
revision of each family is matched to the current repo probe-file SHA-256 so
the next live attempt continues that row unless the probe file is edited
again.
