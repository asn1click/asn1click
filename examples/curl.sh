#!/bin/sh
# asn1click API examples. Reference: https://tools.asn1click.com/doc/api.html
API=https://api.asn1click.com
CAM=uper:0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800

# Decode UPER to JSON; the version is auto-detected from the ITS header
curl -s -X POST "$API/convert" -H "X-From: UPER" -H "X-To: JER" --data "$CAM"

# The same payload as XML
curl -s -X POST "$API/convert" -H "X-From: UPER" -H "X-To: XER" --data "$CAM"

# Generate a random CAM as UPER
curl -s -X POST "$API/generate" -H "X-Ref: _Cam_v2_3" -H "Content-Type: application/json" \
  --data '{"format":"UPER","content":"RANDOM"}'

# Bit-by-bit breakdown
curl -s -X POST "$API/diagnose" -H "X-From: UPER" --data "$CAM"

# Which message types and versions exist
curl -s "$API/message-types"
