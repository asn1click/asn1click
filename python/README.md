# asn1click for Python

Decode, encode, generate and debug ASN.1 messages from Python or the command line, with the
[asn1click](https://asn1click.com) API. The ETSI V2X / C-ITS messages are built in (CAM, DENM, CPM, MAPEM, SPATEM,
IVIM, SREM, SSEM, VAM): the message type and version are auto-detected from the ITS header.

No dependencies: standard library only, Python 3.10+.

```bash
pip install asn1click
```

## Command line

```bash
# UPER (hex or Base64) → JSON; the version is auto-detected
asn1click decode 0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800

# → XML, from a file or standard input
asn1click decode capture.hex --to xml
cat payload.hex | asn1click decode -

# JSON → UPER
asn1click encode cam.json --ref CAM

# A new message: minimal (default), --random or --full, with fields set
asn1click generate DENM --random
asn1click generate CAM --to json --set "speed=50 km/h" --set "stationType=passengerCar"

# Bit-by-bit breakdown; for a broken payload, the field and bit where it breaks
asn1click diagnose 0202000004d2…

# Message types and the version each one uses
asn1click types
```

## Python

```python
import asn1click

cam = asn1click.decode("0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800")
print(cam["header"]["stationId"])                           # 1234

uper = asn1click.encode(cam, ref="CAM")                     # back to UPER hex
denm = asn1click.generate("DENM", content="RANDOM")         # UPER hex
cam2 = asn1click.generate("CAM", format="JER", set={"speed": "50 km/h"})   # a dict

result = asn1click.convert(uper, to="XER")                  # any encoding to any other
print(result.message, result.auto_detected)                 # _Cam_v2_3 True
print(result.data)                                          # the XML

breakdown = asn1click.diagnose("0202ff")                    # also for broken payloads
print(breakdown.get("error"), breakdown.get("failureBit"))
```

Errors raise `asn1click.Error` with the HTTP `status`, the `message` and, for decode failures, `details["failurePath"]`
and `details["failureBit"]`.

`asn1click.Client(base_url=…, token=…, timeout=…)` gives you your own client, for example with a token to use the
ASN.1 modules you uploaded.

## More

- Field syntax for `--set` and units: https://tools.asn1click.com/doc/messages.html
- API reference: https://tools.asn1click.com/doc/api.html
- Web tools: https://tools.asn1click.com
- Issues: https://github.com/asn1click/asn1click/issues

The service does not store the payloads you send, except parcels, which are optional and kept at most 70 minutes: https://tools.asn1click.com/doc/privacy.html
