# ARA 1918 — Smoking and Barbecue Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Baixo, lento e planejado — o stall não vai te surpreender.**

Um planejador low-and-slow: a partir de carne, peso, temperatura do defumador, madeira e sal do rub, estima horas totais (com a janela do stall), pedaços de madeira, gramas de rub e sal, ritmo de borrifar, decisão de embrulhar e temperatura interna alvo.

Local e privado: roda só em `127.0.0.1:19180`, com zero dependências
(só biblioteca padrão), sem nuvem, sem telemetria.
A interface web é trilíngue (inglês padrão, português, espanhol) com
seletor visível e preferência salva.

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

![gráfico](assets/grafico.svg)

## Como rodar

```sh
make demo        # deterministic offline demo
./bin/ara1918 smoke exemplo/defumacao.json
./bin/ara1918 grafico assets/grafico.svg
./bin/ara1918 serve   # http://127.0.0.1:19180
./bin/ara1918 --version
```

Campos de entrada: `meat (brisket|pork_shoulder|ribs|chicken|salmon), weight_kg, smoker_temp_c, wood, rub_salt_pct, wrap` (exemplo/defumacao.json).

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1918","porta":19180}`
- `GET /api/demo` → demo result as JSON
- `POST /api/smoke` with the example JSON → result as JSON

## Testes

```sh
make check   # testes (incl. paridade EN/PT/ES) + diff do gráfico + demo + exemplo
```

## Privacidade

Tudo fica na sua máquina. Sem chamadas de rede, sem contas, sem rastreio.

## Limites honestos

Limites honestos: cada defumador e corte se comporta diferente — cozinhe até temperatura e maciez, não pelo relógio. Mantenha o alimento fora da zona de perigo de 4–60 °C e confira com termômetro de sonda.

## Licença

MIT © 2026 allyxzs
