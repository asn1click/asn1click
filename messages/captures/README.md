# Captures

A capture file, as Wireshark or tcpdump would record it, to test what reads them: the headers around the messages, many
messages in a row, and what to do with the ones that are broken.

| File | What is in it |
|---|---|
| [`mixed-2000.pcap`](mixed-2000.pcap) | 2000 Ethernet packets, one every 10 ms: 1500 CAM 2.3.1, 100 DENM 2.3.1, 100 GeoNetworking beacons and 300 packets of other traffic. |
| [`mixed-2000.expected.json`](mixed-2000.expected.json) | What a reader should find: how many of each, and which packets are broken. |

- Generated, not recorded on a road. The messages are the [minimal CAM](../minimal/CAM/) and the
  [realistic DENM](../realistic/DENM/) of this collection, each from a different station: `stationId` is the packet number
  minus one.
- The CAMs travel in GeoNetworking SHB and BTP-B port 2001, the DENMs in GeoBroadcast (a circle) and port 2002. No security.
- Every 100th packet, from the first, is a CAM cut after 25 bytes: decoding must stop in `highFrequencyContainer`.

To look inside, open it in Wireshark, or paste a packet (as hex) in [asn1click](https://tools.asn1click.com).
