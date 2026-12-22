# Broken messages

The full message of each version, cut after half of its bytes. A decoder must reject them, not crash or return a
partial value as if it were complete. The `.expected.json` next to each one says where the decoding runs out of
data (`failurePath`, `failureBit`), as asn1click reports it: your decoder's message will differ, but it should stop
in the same field.

| Message | Version | Bytes | Files | Decoding stops at |
|---|---|---|---|---|
| CAM | CAM (ETSI EN 302 637-2 v1.4.1) | 30 | [`.uper.hex`](CAM/cam-truncated.uper.hex) · [expected](CAM/cam-truncated.expected.json) | `CAM.cam.camParameters.highFrequencyContainer.rsuContainerHighFrequency.protectedCommunicationZonesRSU[0].expiryTime` (bit 212) |
| CAM | CAM 2.3.1 (ETSI TS 103 900) | 32 | [`.uper.hex`](CAM/cam-2.3.1-truncated.uper.hex) · [expected](CAM/cam-2.3.1-truncated.expected.json) | `CAM.cam.camParameters.highFrequencyContainer.rsuContainerHighFrequency.protectedCommunicationZonesRSU[0].protectedZoneLatitude` (bit 254) |
| CPM | CPM 2.1.1 (ETSI TS 103 324) | 24 | [`.uper.hex`](CPM/cpm-2.1.1-truncated.uper.hex) · [expected](CPM/cpm-2.1.1-truncated.expected.json) | `CollectivePerceptionMessage.payload.managementContainer.referencePosition.positionConfidenceEllipse.semiMajorOrientation` (bit 181) |
| DENM | DENM 2.2.1 (ETSI TS 103 831) | 186 | [`.uper.hex`](DENM/denm-2.2.1-truncated.uper.hex) · [expected](DENM/denm-2.2.1-truncated.expected.json) | `DENM.denm.alacarte.roadWorks.recommendedPath[0].latitude` (bit 1478) |
| DENM | DENM 2.3.1 (ETSI TS 103 831) | 190 | [`.uper.hex`](DENM/denm-2.3.1-truncated.uper.hex) · [expected](DENM/denm-2.3.1-truncated.expected.json) | `DENM.denm.alacarte.roadWorks.incidentIndication.ccAndScc` (bit 1521) |
| IVIM | IVIM v2 (ETSI TS 103 301) | 40 | [`.uper.hex`](IVIM/ivim-v2-truncated.uper.hex) · [expected](IVIM/ivim-v2-truncated.expected.json) | `IVIM.ivi.optional` (bit 321) |
| MAPEM | MAPEM v2 (ETSI TS 103 301) | 99 | [`.uper.hex`](MAPEM/mapem-v2-truncated.uper.hex) · [expected](MAPEM/mapem-v2-truncated.expected.json) | `MAPEM.map.roadSegments[0].name` (bit 793) |
| SPATEM | SPATEM v2 (ETSI TS 103 301) | 40 | [`.uper.hex`](SPATEM/spatem-v2-truncated.uper.hex) · [expected](SPATEM/spatem-v2-truncated.expected.json) | `SPATEM.spat.intersections[0].states[0].signalGroup` (bit 324) |
| SREM | SREM v2 (ETSI TS 103 301) | 35 | [`.uper.hex`](SREM/srem-v2-truncated.uper.hex) · [expected](SREM/srem-v2-truncated.expected.json) | `SREM.srm.requestor.type.iso3883` (bit 283) |
| SSEM | SSEM v2 (ETSI TS 103 301) | 20 | [`.uper.hex`](SSEM/ssem-v2-truncated.uper.hex) · [expected](SSEM/ssem-v2-truncated.expected.json) | `SSEM.ssm.status[0].sigStatus[0].requester.id.entityID` (bit 161) |
| VAM | VAM 2.3.1 (ETSI TS 103 300-3) | 227 | [`.uper.hex`](VAM/vam-2.3.1-truncated.uper.hex) · [expected](VAM/vam-2.3.1-truncated.expected.json) | `VAM.vam.vamParameters.vruMotionPredictionContainer.pathHistory` (bit 1816) |
| VAM | VAM 2.4.1 (ETSI TS 103 300-3) | 69 | [`.uper.hex`](VAM/vam-2.4.1-truncated.uper.hex) · [expected](VAM/vam-2.4.1-truncated.expected.json) | `VAM.vam.vamParameters.vruLowFrequencyContainer.exteriorLights.vehicular` (bit 552) |

