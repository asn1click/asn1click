# Captures

A capture file, as Wireshark or tcpdump would record it, to test what reads them: the headers around the messages, many
messages in a row, and what to do with the ones that are broken.

| File | What is in it |
|---|---|
| [`mixed-2000.pcap`](mixed-2000.pcap) | 2000 Ethernet packets, one every 10 ms: 1500 CAM 2.3.1, 100 signed CAMs, 100 DENM 2.3.1, 100 GeoNetworking beacons, 20 encrypted packets and 180 packets of other traffic. |
| [`mixed-2000.expected.json`](mixed-2000.expected.json) | What a reader should find: how many of each, which packets are signed, encrypted or broken. |

- Generated, not recorded on a road. The messages are the [minimal CAM](../minimal/CAM/) and the
  [realistic DENM](../realistic/DENM/) of this collection, each from a different station: `stationId` is the packet number
  minus one.
- The CAMs travel in GeoNetworking SHB and BTP-B port 2001, the DENMs in GeoBroadcast (a circle) and port 2002, without
  security.
- The signed CAMs (one in every 20 packets) are a real one, from a VW Golf 8: IEEE 1609.2 / ETSI TS 103 097 with its
  signature and certificate, taken from [Vanetza](https://github.com/riebl/vanetza)'s tests
  (`vanetza/security/tests/secured_message_v3.cpp`). A signature covers the bytes it signs, so all 100 are the same
  packet: `stationId` 1779196626.
- The encrypted packets (one in every 100) are IEEE 1609.2 `encryptedData` with dummy content: a reader should say it
  can't open them without the key.
- Every 100th packet, from the first, is a CAM cut after 25 bytes: decoding must stop in `highFrequencyContainer`.

To look inside, open it in Wireshark, or paste a packet (as hex) in [asn1click](https://tools.asn1click.com).
