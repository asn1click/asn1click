"""Decode a UPER payload with the asn1click API. Standard library only (Python 3.10+).

    python3 decode.py 0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800
"""
import json
import sys
import urllib.request

API = "https://api.asn1click.com"


def convert(payload: str, to: str = "JER", ref: str | None = None) -> tuple[str, str]:
    """Return (result, version used). payload = hex or Base64 UPER; to = JER, XER or UPER."""
    # a User-Agent of your own: the default "Python-urllib" is blocked by the CDN
    headers = {"X-From": "UPER", "X-To": to, "User-Agent": "asn1click-example/1.0"}
    if ref:
        headers["X-Ref"] = ref  # omit to auto-detect from the ITS header
    req = urllib.request.Request(f"{API}/convert", data=payload.encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req) as r:
        return r.read().decode(), r.headers.get("X-Resolved-Message", "")


if __name__ == "__main__":
    hex_payload = sys.argv[1] if len(sys.argv) > 1 else \
        "0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800"
    body, version = convert(hex_payload)
    message = json.loads(body)
    print("version:", version)
    print("station:", message["header"]["stationId"])
    print(json.dumps(message, indent=2))
