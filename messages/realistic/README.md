# Realistic messages

One scene, in the default version of each message type: the intersection of Friedrichstrasse and Unter den Linden in
Berlin, on 2026-12-09 at 10:00 UTC. A car drives towards it and sees two vehicles, road works close a lane with a
speed limit, a pedestrian crosses, the traffic light describes its lanes and phases, and a bus asks for priority and
gets it. Positions, times and ids fit together across the messages (intersection 1234, the car is station 1001, the
bus 5001).

Each message was built from the minimal one with APL commands, listed in [`index.json`](../index.json) (`apl`),
and encoded by asn1click. The second row of each message says what it describes.

See the [main README](../README.md) for the file formats and how the samples were checked.

| Message | Version | Bytes | Files | asn1tools | Vanetza (asn1c) | Open |
|---|---|---|---|---|---|---|
| CAM | CAM 2.3.1 (ETSI TS 103 900) | 43 | [UPER](CAM/cam-2.3.1.uper.hex) · [JER](CAM/cam-2.3.1.jer.json) · [XER](CAM/cam-2.3.1.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0202000003e90000405a9e4bca0e689558000000000032898000384002b68002d0929403ff01fff8010000) |
| | | | A passenger car driving east on Unter den Linden at 50 km/h, 60 m before the intersection, low beams on. | | | |
| CPM | CPM 2.1.1 (ETSI TS 103 324) | 68 | [UPER](CPM/cpm-2.1.1.uper.hex) · [JER](CPM/cpm-2.1.1.jer.json) · [XER](CPM/cpm-2.1.1.xer.xml) | – (asn1tools: value unions) | – (difference 4) | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020e000003e902a22e10f222a792f8c39a260b40000000000ca2601003038400422010090010000c00209c4031800000c4005b28008000a0010384018c02bc0620035400) |
| | | | The car of the CAM, 20 m before the intersection, sees a car stopped 25 m ahead in its lane and a bus 18 m ahead in the lane to its left. | | | |
| DENM | DENM 2.3.1 (ETSI TS 103 831) | 45 | [UPER](DENM/denm-2.3.1.uper.hex) · [JER](DENM/denm-2.3.1.jer.json) · [XER](DENM/denm-2.3.1.xer.xml) | ok | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0201000007d181000000000000151170879105445c21e4454f24eb07344cde80000000001944c0384007880304) |
| | | | Road works on Friedrichstrasse just south of the intersection: a lane closed, announced by the road operator's roadside unit, valid for 8 hours. | | | |
| IVIM | IVIM v2 (ETSI TS 103 301) | 57 | [UPER](IVIM/ivim-v2.uper.hex) · [JER](IVIM/ivim-v2.jer.json) · [XER](IVIM/ivim-v2.xer.xml) · [UPER asn1c](IVIM/ivim-v2.asn1c.uper.hex) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=0206000007d1a08500040000a88b843c88020153c93ac1cd1337a00000000006513000100002ee6bbfffeee6bbfffe20100000003028e4243c) |
| | | | A 30 km/h speed limit on Friedrichstrasse during the road works, valid in a 200 m zone south of the intersection. | | | |
| MAPEM | MAPEM v2 (ETSI TS 103 301) | 60 | [UPER](MAPEM/mapem-v2.uper.hex) · [JER](MAPEM/mapem-v2.jer.json) · [XER](MAPEM/mapem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020500000fa1483c30c0101004d2022a79305439a2662c0145012401140000000046a0ec03224400012050000220044400000000b2c1d807bb880000) |
| | | | The intersection (id 1234) as its traffic light controller describes it: the eastbound approach lane from the west, which may go straight on signal group 1, and the eastbound exit lane. | | | |
| SPATEM | SPATEM v2 (ETSI TS 103 301) | 32 | [UPER](SPATEM/spatem-v2.uper.hex) · [JER](SPATEM/spatem-v2.jer.json) · [XER](SPATEM/spatem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020400000fa100180269010000786180000010010464006400960010218003e8) |
| | | | The same intersection's traffic light at 10:00:00: signal group 1 (eastbound, straight) green until 10:00:20 at the earliest, signal group 2 (the crossing street) red. | | | |
| SREM | SREM v2 (ETSI TS 103 301) | 46 | [UPER](SREM/srem-v2.uper.hex) · [JER](SREM/srem-v2.jer.json) · [XER](SREM/srem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=02090000138973c30c0000010390134804801004f0c30ea604e20c0800009c4800b153c97621cd11c0a0e1020d08) |
| | | | A bus approaching on lane 1 asks the traffic light of intersection 1234 for priority, to go straight to lane 2 in about 30 seconds. | | | |
| SSEM | SSEM v2 (ETSI TS 103 301) | 28 | [UPER](SSEM/ssem-v2.uper.hex) · [JER](SSEM/ssem-v2.jer.json) · [XER](SSEM/ssem-v2.xer.xml) | – | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=020a00000fa167861801f402000813480c1400004e24040820040120) |
| | | | The traffic light of intersection 1234 answers the bus: priority granted for its request. | | | |
| VAM | VAM 2.3.1 (ETSI TS 103 300-3) | 34 | [UPER](VAM/vam-2.3.1.uper.hex) · [JER](VAM/vam-2.3.1.jer.json) · [XER](VAM/vam-2.3.1.xer.xml) | ok | ok | [decode](https://tools.asn1click.com/?from=UPER&to=APL&payload=031000000bb900000006a79318039a265000000000000ca260000384000230028000) |
| | | | A pedestrian crossing Unter den Linden at the intersection, walking south at 1.4 m/s. | | | |

