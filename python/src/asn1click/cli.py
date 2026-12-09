"""The ``asn1click`` command.

    asn1click decode 0202000004d2…            UPER (hex or Base64) → JSON
    asn1click decode capture.hex --to xer     → XML
    asn1click encode cam.json --ref CAM       JSON → UPER hex
    asn1click generate DENM --random --set "stationType=passengerCar"
    asn1click diagnose 0202000004d2…          bit-by-bit breakdown
    asn1click types                           message types and default versions

A payload argument can be the value itself, a file name, or "-" for standard input.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__
from .client import Client, Error


def _read(arg: str) -> str:
    if arg == "-":
        return sys.stdin.read().strip()
    if os.path.isfile(arg):
        with open(arg, encoding="utf-8") as f:
            return f.read().strip()
    return arg.strip()


def _note(args, result) -> None:
    if not args.quiet and result.message:
        how = "auto-detected as" if result.auto_detected else "using"
        print(f"# {how} {result.message}", file=sys.stderr)


def _pretty(text: str, fmt: str) -> str:
    if fmt.upper() in ("JER", "JSON"):
        try:
            return json.dumps(json.loads(text), indent=2, ensure_ascii=False)
        except ValueError:
            pass
    return text


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="asn1click", description="Decode, encode, generate and debug ASN.1 messages "
                                "(ETSI V2X built in) with the asn1click API. Docs: https://tools.asn1click.com/doc/")
    p.add_argument("--version", action="version", version=f"asn1click {__version__}")
    p.add_argument("--api", default=os.environ.get("ASN1CLICK_API", "https://api.asn1click.com"),
                   help="API base URL (env ASN1CLICK_API)")
    p.add_argument("-q", "--quiet", action="store_true", help="don't print which version was used")
    common = argparse.ArgumentParser(add_help=False)   # -q also after the subcommand
    common.add_argument("-q", "--quiet", action="store_true", default=argparse.SUPPRESS,
                        help="don't print which version was used")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("decode", parents=[common], help="UPER (hex or Base64) → JSON or XML")
    d.add_argument("payload", help="the payload, a file, or - for stdin")
    d.add_argument("--to", default="JER", help="JER/json (default) or XER/xml")
    d.add_argument("--ref", help="message, e.g. CAM or _Cam_v2_3 (default: auto-detect from the header)")
    d.add_argument("--compat", choices=["standard", "asn1c"])

    e = sub.add_parser("encode", parents=[common], help="JSON or XML → UPER")
    e.add_argument("message", help="the JSON/XML, a file, or - for stdin")
    e.add_argument("--ref", required=True, help="message, e.g. CAM or _Cam_v2_3")
    e.add_argument("--from", dest="from_", default="JER", help="JER/json (default) or XER/xml")
    e.add_argument("--to", default="UPER", help="UPER (default) or WER")
    e.add_argument("--base64", action="store_true", help="output Base64 instead of hex")
    e.add_argument("--compat", choices=["standard", "asn1c"])

    c = sub.add_parser("convert", parents=[common], help="any encoding → any other")
    c.add_argument("payload", help="the payload, a file, or - for stdin")
    c.add_argument("--from", dest="from_", required=True, help="UPER, WER, JER/json or XER/xml")
    c.add_argument("--to", required=True, help="UPER, WER, JER/json or XER/xml")
    c.add_argument("--ref", help="message (default: auto-detect from a UPER header)")
    c.add_argument("--base64", action="store_true", help="UPER/WER output as Base64")
    c.add_argument("--compat", choices=["standard", "asn1c"])

    g = sub.add_parser("generate", parents=[common], help="a new message")
    g.add_argument("ref", help="message type or version, e.g. CAM, DENM, _Cam_v2_3")
    g.add_argument("--to", default="UPER", help="UPER (default), WER, JER/json or XER/xml")
    size = g.add_mutually_exclusive_group()
    size.add_argument("--random", action="store_true", help="random values (default: minimal)")
    size.add_argument("--full", action="store_true", help="every optional field present")
    g.add_argument("--set", action="append", default=[], metavar="FIELD=VALUE",
                   help='set a field, e.g. --set "speed=50 km/h" (repeatable)')

    x = sub.add_parser("diagnose", parents=[common], help="bit-by-bit breakdown of a UPER payload")
    x.add_argument("payload", help="the payload, a file, or - for stdin")
    x.add_argument("--ref", help="message (default: auto-detect)")
    x.add_argument("--json", action="store_true", help="the raw JSON breakdown")

    sub.add_parser("types", help="message types and the version each one uses")

    args = p.parse_args(argv)
    client = Client(base_url=args.api)
    try:
        if args.cmd == "decode":
            r = client.convert(_read(args.payload), to=args.to, ref=args.ref, compat=args.compat)
            _note(args, r)
            print(_pretty(r.data, args.to))
        elif args.cmd == "encode":
            r = client.convert(_read(args.message), to=args.to, from_=args.from_, ref=args.ref, compat=args.compat,
                               binary="base64" if args.base64 else None)
            _note(args, r)
            print(r.hex)
        elif args.cmd == "convert":
            r = client.convert(_read(args.payload), to=args.to, from_=args.from_, ref=args.ref, compat=args.compat,
                               binary="base64" if args.base64 else None)
            _note(args, r)
            print(_pretty(r.data, args.to))
        elif args.cmd == "generate":
            out = client.generate(args.ref, format=args.to, set=args.set,
                                  content="RANDOM" if args.random else "FULL" if args.full else "MINIMAL")
            print(json.dumps(out, indent=2, ensure_ascii=False) if isinstance(out, dict) else out)
        elif args.cmd == "diagnose":
            d = client.diagnose(_read(args.payload), ref=args.ref)
            if args.json:
                print(json.dumps(d, indent=2, ensure_ascii=False))
            else:
                for en in d.get("entries", []):
                    value = en.get("value", "")
                    print(f"{en.get('start', ''):>5}-{en.get('end', ''):<5} {en.get('bits', ''):<24} "
                          f"{en.get('path', '')}" + (f" = {value}" if value != "" else ""))
                print(f"# {d.get('decodedBits')} of {d.get('payloadBits')} bits decoded"
                      + (f", {d['constraintViolations']} constraint violations" if d.get("constraintViolations") else ""))
                if d.get("error"):
                    print(f"# error at bit {d.get('failureBit')} ({d.get('failurePath')}): {d['error']}")
                    return 1
        elif args.cmd == "types":
            for t in client.message_types():
                print(f"{t['name']:<7} {t.get('effective') or t.get('default') or '':<14} {t.get('summary', '')}")
    except Error as err:
        print(f"asn1click: {err.message}", file=sys.stderr)
        if err.details.get("failurePath"):
            print(f"  at {err.details['failurePath']} (bit {err.details.get('failureBit')}); "
                  f"try: asn1click diagnose", file=sys.stderr)
        return 1
    except (OSError, ValueError) as err:
        print(f"asn1click: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
