# V2X test messages

Encoded ETSI ITS messages for testing decoders, encoders and V2X stacks: every message type and version asn1click knows
(CAM, DENM, CPM, VAM, MAPEM, SPATEM, SREM, SSEM, IVIM), each in **UPER**, **JER** (JSON) and **XER** (XML), and each one
checked against other ASN.1 implementations.

| Folder | What is in it |
|---|---|
| [`minimal/`](minimal/) | Only the mandatory fields. The smallest valid message of each version. |
| [`full/`](full/) | Every optional field and extension present: the largest structure of each version. |
| [`random/`](random/) | Three random valid messages per version: random choices, list lengths, optional fields and values. |
| [`realistic/`](realistic/) | One scene at a Berlin intersection, a message of each type: a car at 50 km/h, road works and a 30 km/h limit, a pedestrian, the traffic light's map and phases, a bus asking for priority. |
| [`broken/`](broken/) | Payloads cut in half on purpose, with the error a decoder should report and where. |
| [`captures/`](captures/) | A capture file (`.pcap`) with 2000 packets: CAMs (some signed), DENMs, beacons, encrypted packets, other traffic and some broken messages. |

[`index.json`](index.json) lists every sample with its version, size, path and check results, for scripts.

## Files

Each sample is one name with several extensions:

| File | Contents |
|---|---|
| `*.uper.hex` | UPER (X.691 unaligned PER), as hex. The reference: this is what goes over the air. |
| `*.jer.json` | The same value in JER (X.697 JSON encoding rules). |
| `*.xer.xml` | The same value in XER (X.693 XML encoding rules). |
| `*.asn1c.uper.hex` | Only where it differs: the bits asn1c-based stacks (Vanetza and others) produce for the same value. See below. |

Every sample has a "decode" link that opens it in [asn1click](https://tools.asn1click.com), where you can see it
field by field and bit by bit.

## How they were checked

- **asn1tools** (Python, X.691): decodes our UPER, re-encodes it to the same bits, and its JER matches ours field by
  field. asn1tools cannot compile some of the ETSI modules (DSRC-based messages, CPM, CAM 2.3.1): those show `–`.
- **Vanetza** (C, asn1c, ETSI release 1 and 2 at commit `3b9a544`): decodes the asn1c variant of the sample. DENM 2.2.1,
  which Vanetza does not ship, shows `–`.

## Known differences between implementations

These are not errors in the samples, but places where correct implementations may produce different bits:

1. **DEFAULT values.** A field equal to its DEFAULT is left out of the encoding here. X.691 lets an encoder include
   it, and asn1tools does. Both decode to the same value.
2. **Serially applied constraints.** In `PathPredicted2.pathPredicted PathPredicted (WITH COMPONENT ...)` the last
   constraint removes the extensibility of the `SIZE(1..16,...)` before it (X.691 10.3.20, X.680 50.11), so the length
   has no extension bit. asn1c agrees. asn1tools keeps the bit, so it cannot read these messages.
3. **Where asn1c departs from X.691.** asn1c merges extension additions into the root
   (`SIZE(1..16,...,17..40)` becomes `(1..40,...)`), and writes the extensible id of CAM 2.3.1 extension containers
   without its extension bit. Those samples come with an `.asn1c.uper.hex` file: use it to test against Vanetza.
4. **CPM 2.1.1, VAM 2.3.1 and the CDD.** The ETSI CPM 2.1.1 and VAM 2.3.1 modules import CDD 3.1 (ETSI TS 102 894-2
   v2.1.1), as ETSI publishes them. Vanetza changed both imports to CDD 4.3, where some types are encoded
   differently: `VruSubProfileMotorcyclist` is an ENUMERATED in 3.1 and an INTEGER in 4.3, the correlation matrix
   columns (`LowerTriangularPositiveSemidefiniteMatrixColumns`) are `SIZE(1..13)` in 3.1 and `SIZE(1..13,...)` in 4.3,
   and `GeneralizedLanePosition`, `ClusterBreakupReason` and others changed. A CPM with a motorcyclist or a correlation
   matrix, and most VAM 2.3.1 messages, therefore read differently in Vanetza; those show "difference 4" and are
   checked with asn1tools against the ETSI texts. The random CPM samples avoid the difference, so they decode in both.
5. **XML of open types.** In XER the containers chosen by an id (CPM containers, CAM 2.3.1 extension containers)
   are written by name, `<perceivedObjectContainer>...`. JER writes them as X.697 says, `{"containerId": 5,
   "containerData": {...}}` (since December 2026; before, JER also used the name). UPER is unaffected.

## License

Free to use under the [MIT License](../LICENSE) of this repository, in tests, products and papers.

## Regenerating

These files are generated, not written by hand: produced by the asn1click API, then checked by the tools above.
Found a sample that your decoder reads differently? [Open an issue](https://github.com/asn1click/asn1click/issues/new/choose)
with the file name and what your decoder says.
