# Minimal messages

Only the mandatory fields of each version, with the smallest valid values: the shortest encoding a decoder must
accept. Useful as a first test of a new decoder and to check headers (`protocolVersion`, `messageId`).

See the [main README](../README.md) for the file formats and how the samples were checked.

| Message | Version | Bytes | Files | asn1tools | Vanetza (asn1c) | Open |
|---|---|---|---|---|---|---|
| CAM | CAM (ETSI EN 302 637-2 v1.4.1) | 41 | [UPER](CAM/cam.uper.hex) · [JER](CAM/cam.jer.json) · [XER](CAM/cam.xer.xml) | ok | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=02020000000000000006b49d200d693a40000000000030d4000000000000000000028003ff01fff800) |
| CAM | CAM 2.3.1 (ETSI TS 103 900) | 41 | [UPER](CAM/cam-2.3.1.uper.hex) · [JER](CAM/cam-2.3.1.jer.json) · [XER](CAM/cam-2.3.1.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=02020000000000000006b49d200d693a40000000000030d4000000000000000000028003ff01fff800) |
| CPM | CPM 2.1.1 (ETSI TS 103 324) | 32 | [UPER](CPM/cpm-2.1.1.uper.hex) · [JER](CPM/cpm-2.1.1.jer.json) · [XER](CPM/cpm-2.1.1.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020e00000000000000000001ad2748035a4e9000000000000c35000003000000) |
| DENM | DENM 2.2.1 (ETSI TS 103 831) | 43 | [UPER](DENM/denm-2.2.1.uper.hex) · [JER](DENM/denm-2.2.1.jer.json) · [XER](DENM/denm-2.2.1.xer.xml) | ok | – | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0201000000000100000000000000000000000000000000035a4e9006b49d200000000000186a0000000000) |
| DENM | DENM 2.3.1 (ETSI TS 103 831) | 43 | [UPER](DENM/denm-2.3.1.uper.hex) · [JER](DENM/denm-2.3.1.jer.json) · [XER](DENM/denm-2.3.1.xer.xml) | ok | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0201000000000100000000000000000000000000000000035a4e9006b49d200000000000186a0000000000) |
| IVIM | IVIM v2 (ETSI TS 103 301) | 13 | [UPER](IVIM/ivim-v2.uper.hex) · [JER](IVIM/ivim-v2.jer.json) · [XER](IVIM/ivim-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=02060000000000000000000000) |
| MAPEM | MAPEM v2 (ETSI TS 103 301) | 8 | [UPER](MAPEM/mapem-v2.uper.hex) · [JER](MAPEM/mapem-v2.jer.json) · [XER](MAPEM/mapem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0205000000000000) |
| SPATEM | SPATEM v2 (ETSI TS 103 301) | 17 | [UPER](SPATEM/spatem-v2.uper.hex) · [JER](SPATEM/spatem-v2.jer.json) · [XER](SPATEM/spatem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0204000000000000000000000000000000) |
| SREM | SREM v2 (ETSI TS 103 301) | 14 | [UPER](SREM/srem-v2.uper.hex) · [JER](SREM/srem-v2.jer.json) · [XER](SREM/srem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0209000000000000000000000000) |
| SSEM | SSEM v2 (ETSI TS 103 301) | 16 | [UPER](SSEM/ssem-v2.uper.hex) · [JER](SSEM/ssem-v2.jer.json) · [XER](SSEM/ssem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020a0000000000000000000000000000) |
| VAM | VAM 2.3.1 (ETSI TS 103 300-3) | 34 | [UPER](VAM/vam-2.3.1.uper.hex) · [JER](VAM/vam-2.3.1.jer.json) · [XER](VAM/vam-2.3.1.xer.xml) | ok | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=03100000000000000001ad2748035a4e9000000000000c3500000000000000028000) |
| VAM | VAM 2.4.1 (ETSI TS 103 300-3) | 34 | [UPER](VAM/vam-2.4.1.uper.hex) · [JER](VAM/vam-2.4.1.jer.json) · [XER](VAM/vam-2.4.1.xer.xml) | ok | – | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=03100000000000000001ad2748035a4e9000000000000c3500000000000000028000) |

