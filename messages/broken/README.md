# Broken messages

The full message of each version, cut after half of its bytes. A decoder must reject them, not crash or return a
partial value as if it were complete. The `.expected.json` next to each one says where the decoding runs out of
data (`failurePath`, `failureBit`), as asn1click reports it: your decoder's message will differ, but it should stop
in the same field.

| Message | Version | Bytes | Files | Decoding stops at |
|---|---|---|---|---|
| CAM | CAM (ETSI EN 302 637-2 v1.4.1) | 36 | [`.uper.hex`](CAM/cam-truncated.uper.hex) · [expected](CAM/cam-truncated.expected.json) | `CAM.cam.camParameters.highFrequencyContainer.basicVehicleContainerHighFrequency.curvature.curvatureValue` (bit 285) |
| CAM | CAM 2.3.1 (ETSI TS 103 900) | 52 | [`.uper.hex`](CAM/cam-2.3.1-truncated.uper.hex) · [expected](CAM/cam-2.3.1-truncated.expected.json) | `CAM.cam.camParameters.highFrequencyContainer.basicVehicleContainerHighFrequency.cenDsrcTollingZone.protectedZoneLatitude` (bit 387) |
| CPM | CPM 2.1.1 (ETSI TS 103 324) | 25 | [`.uper.hex`](CPM/cpm-2.1.1-truncated.uper.hex) · [expected](CPM/cpm-2.1.1-truncated.expected.json) | `CollectivePerceptionMessage.payload.managementContainer.referencePosition.altitude.altitudeValue` (bit 193) |
| DENM | DENM 2.2.1 (ETSI TS 103 831) | 196 | [`.uper.hex`](DENM/denm-2.2.1-truncated.uper.hex) · [expected](DENM/denm-2.2.1-truncated.expected.json) | `DENM.denm.alacarte.roadWorks.recommendedPath[0].positionConfidenceEllipse.semiMajorConfidence` (bit 1557) |
| DENM | DENM 2.3.1 (ETSI TS 103 831) | 188 | [`.uper.hex`](DENM/denm-2.3.1-truncated.uper.hex) · [expected](DENM/denm-2.3.1-truncated.expected.json) | `DENM.denm.alacarte.roadWorks.recommendedPath[0].latitude` (bit 1503) |
| IVIM | IVIM v2 (ETSI TS 103 301) | 49 | [`.uper.hex`](IVIM/ivim-v2-truncated.uper.hex) · [expected](IVIM/ivim-v2-truncated.expected.json) | `IVIM.ivi.optional[0].rcc[0].laneConfiguration[0].validity.month-day.dateRangeEndMonthDay.day` (bit 390) |
| MAPEM | MAPEM v2 (ETSI TS 103 301) | 107 | [`.uper.hex`](MAPEM/mapem-v2-truncated.uper.hex) · [expected](MAPEM/mapem-v2-truncated.expected.json) | `MAPEM.map.roadSegments[0].id.region` (bit 845) |
| SPATEM | SPATEM v2 (ETSI TS 103 301) | 40 | [`.uper.hex`](SPATEM/spatem-v2-truncated.uper.hex) · [expected](SPATEM/spatem-v2-truncated.expected.json) | `SPATEM.spat.intersections[0].states[0].signalGroup` (bit 324) |
| SREM | SREM v2 (ETSI TS 103 301) | 35 | [`.uper.hex`](SREM/srem-v2-truncated.uper.hex) · [expected](SREM/srem-v2-truncated.expected.json) | `SREM.srm.requestor.type.iso3883` (bit 282) |
| SSEM | SSEM v2 (ETSI TS 103 301) | 20 | [`.uper.hex`](SSEM/ssem-v2-truncated.uper.hex) · [expected](SSEM/ssem-v2-truncated.expected.json) | `SSEM.ssm.status[0].sigStatus[0].requester.id.stationID` (bit 158) |
| VAM | VAM 2.3.1 (ETSI TS 103 300-3) | 67 | [`.uper.hex`](VAM/vam-2.3.1-truncated.uper.hex) · [expected](VAM/vam-2.3.1-truncated.expected.json) | `VAM.vam.vamParameters.vruLowFrequencyContainer.exteriorLights.vruSpecific` (bit 537) |

