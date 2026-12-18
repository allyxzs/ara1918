import json
import sys

from . import __version__
from .core import demo_request, plan_smoke
from .grafico import grafico_svg


def print_result(res):
    print(res["headline"])
    for row in res["rows"]:
        print("%-24s %-30s %s" % (row["label"], row["value"], row["note"]))
    print("total %.1f h · wood %d chunks · rub %.0f g (salt %.0f g) · target %d °C"
          % (res["hours"], res["wood_chunks"], res["rub_g"], res["salt_g"],
             res["target_temp_c"]))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1918 " + __version__)
        elif cmd == "demo":
            print("ARA 1918 — Smoking and Barbecue Planner (demo, 2026-12-18)")
            print_result(plan_smoke(demo_request()))
        elif cmd == "smoke":
            if len(args) < 2:
                print("usage: ara1918 smoke exemplo/defumacao.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(plan_smoke(json.load(fh)))
        elif cmd == "grafico":
            svg = grafico_svg(plan_smoke(demo_request()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
                print("grafico written to " + args[1])
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: ara1918 [demo|smoke <file>|grafico [path]|serve|--version]",
                  file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
