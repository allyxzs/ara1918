# ARA 1918 — Smoking and Barbecue Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Low, slow and planned — the stall will not surprise you.**

A low-and-slow planner: from meat, weight, smoker temperature, wood and rub salt it estimates total hours (with the stall window), wood chunks, rub and salt grams, spritz rhythm, wrap decision and target internal temperature.

Local-first and private: it runs only on `127.0.0.1:19180`, with zero
dependencies (standard library only), no cloud, no telemetry.
The web interface is trilingual (English by default, Português, Español)
with a visible selector and a saved preference.

## Demo

```
ARA 1918 — Smoking and Barbecue Planner (demo, 2026-12-18)
pork shoulder 3.4 kg at 115 °C — about 4.9 h, target 95 °C
Fire and wood            oak · 4 chunks                 Clean, thin blue smoke; thick white smoke turns bitter.
Rub                      75 g rub · 31 g salt           Salt at 0.9% of meat weight; rest rubbed overnight if you can.
Set the bark             first 2 h untouched            No peeking: bark needs dry heat before any spritz.
The stall (65-75 °C)     expect h 2.0-3.0               Evaporative cooling parks the temperature. Patience, or wrap.
Wrap decision            wrap in paper/foil             Wrapping saves ~15% time and softens bark; paper keeps more crust.
Spritz                   every 45 min · ~3 times        Water or diluted apple juice, only after the bark sets.
Done                     95 °C internal + probe-tender  Cook to tenderness, not to the clock. Rest wrapped 30-60 min.
Food safety              avoid 4-60 °C zone             Verify with a probe thermometer; chill leftovers fast.
total 4.9 h · wood 4 chunks · rub 75 g (salt 31 g) · target 95 °C
```

![print](assets/print.png)

![chart](assets/grafico.svg)

## Run

```sh
make demo        # deterministic offline demo
./bin/ara1918 smoke exemplo/defumacao.json
./bin/ara1918 grafico assets/grafico.svg
./bin/ara1918 serve   # http://127.0.0.1:19180
./bin/ara1918 --version
```

Input fields: `meat (brisket|pork_shoulder|ribs|chicken|salmon), weight_kg, smoker_temp_c, wood, rub_salt_pct, wrap` (exemplo/defumacao.json).

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1918","porta":19180}`
- `GET /api/demo` → demo result as JSON
- `POST /api/smoke` with the example JSON → result as JSON

## Tests

```sh
make check   # tests (incl. EN/PT/ES parity) + chart byte-diff + demo + example
```

## Privacy

Everything stays on your machine. No network calls, no accounts, no tracking.

## Honest limits

Honest limits: every smoker and cut behaves differently — cook to temperature and tenderness, not to the clock. Keep food out of the 4–60 °C danger zone and verify with a probe thermometer.

## License

MIT © 2026 allyxzs
