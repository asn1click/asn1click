<p align="center"><img src="assets/asn1click-logo.png" alt="asn1click" width="96"></p>

<h1 align="center">asn1click</h1>

**We speak ASN.1.** Decode, encode, generate and debug ASN.1 messages in UPER, XML and JSON, in the browser, from
an API, or from your AI assistant. The ETSI V2X / C-ITS messages are built in (CAM, DENM, CPM, MAPEM, SPATEM, IVIM,
SREM, SSEM, VAM), or upload your own ASN.1 files.

- **Web tools:** https://tools.asn1click.com
- **Website:** https://asn1click.com
- **Docs:** https://tools.asn1click.com/doc/

This repository holds the public side of asn1click: examples, a set of V2X test messages, client configuration and
the **issue tracker**.
The service itself is hosted; its code is not in this repository.

## What it does

- **Decode** a UPER payload (hex or Base64) into JSON or XML. The message type and version are auto-detected from
  the ITS header, and values can be read in physical units (speed in km/h, not `1389`).
- **Encode** JSON (JER) or XML (XER) back into UPER.
- **Generate** a valid message (minimal, random or full) and set the fields you need.
- **Diagnose** a payload bit by bit: every field with its bits, raw and decoded value. A broken payload shows the
  field and the bit where decoding stops.
- **Your own ASN.1:** upload your modules (J2735, proprietary extensions, other protocols) and use them the same way.

## Try it

Paste a payload into the web tools, for example a CAM:
https://tools.asn1click.com/decode/cam

Or from the command line:

```bash
curl -X POST "https://api.asn1click.com/convert" \
  -H "X-From: UPER" -H "X-To: JER" \
  --data "uper:0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800"
```

The answer is the CAM as JSON. The `X-Resolved-Message` response header says which version was used.

## V2X test messages

[`messages/`](messages/): encoded ETSI messages for testing decoders and V2X stacks. Every type and version
(CAM, DENM, CPM, VAM, MAPEM, SPATEM, SREM, SSEM, IVIM), minimal, full, random, a realistic scene at a Berlin
intersection, and broken on purpose; each in UPER, JER and XER, checked against asn1tools and Vanetza.

## API

Base URL: `https://api.asn1click.com`. Full reference: https://tools.asn1click.com/doc/api.html

| Endpoint | What it does |
|---|---|
| `POST /convert` | Between UPER, JER (JSON) and XER (XML). Headers `X-From`, `X-To`; `X-Ref` optional (auto-detect) |
| `POST /generate` | A new message. Header `X-Ref`; body `{"format", "content", "overrides"}` |
| `POST /diagnose` | Bit-level breakdown of a UPER payload, also a broken one |
| `GET /message-types`, `GET /messages`, `GET /modules` | What is available |

Examples in [`examples/`](examples/): [curl](examples/curl.sh), [Python](examples/decode.py),
[JavaScript](examples/decode.mjs).

## Python and command line

[`python/`](python/): a client with no dependencies and an `asn1click` command.

```bash
pip install asn1click
asn1click decode 0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800
asn1click generate DENM --random --set "stationType=passengerCar"
asn1click diagnose payload.hex
```

```python
import asn1click
cam = asn1click.decode("0202000004d2…")
uper = asn1click.encode(cam, ref="CAM")
```

## AI assistants (MCP)

asn1click is a remote MCP server, so Claude, ChatGPT, Cursor and other MCP clients can decode, generate, modify and
explain messages with it.

Server URL (Streamable HTTP): `https://mcp.asn1click.com/mcp`

- **Claude (web or desktop):** Settings → Connectors → Add custom connector, with that URL.
- **Claude Code:**
  ```bash
  claude mcp add --transport http asn1click https://mcp.asn1click.com/mcp
  ```
- **Cursor** (`~/.cursor/mcp.json`) and **VS Code** (`.vscode/mcp.json`, key `servers` instead of `mcpServers`):
  ```json
  { "mcpServers": { "asn1click": { "url": "https://mcp.asn1click.com/mcp" } } }
  ```

- **Claude Code plugin** (the MCP server plus a skill with recipes for decoding, debugging and generating):
  ```
  /plugin marketplace add asn1click/asn1click
  /plugin install asn1click@asn1click
  ```

Things to ask: *"Decode this CAM: uper:0202…"*, *"Generate a DENM for roadworks 300 m ahead and give me the UPER"*,
*"Why does this payload fail to decode?"*, *"What changed in CPM between versions 1 and 2?"*.
More: https://tools.asn1click.com/doc/mcp.html

[![asn1click MCP connector](https://glama.ai/mcp/connectors/com.asn1click/asn1click/badges/score.svg)](https://glama.ai/mcp/connectors/com.asn1click/asn1click)

## Issues and feedback

Found a payload that decodes wrong, a message or version that is missing, or an idea?
[Open an issue](../../issues/new/choose). If you include a payload, make sure it contains nothing confidential:
issues are public. For private matters use the [contact form](https://tools.asn1click.com/contact.html).

Roadmap: https://tools.asn1click.com/doc/roadmap.html

## Privacy

Signed in, the service does not store the payloads you send, except parcels, which are optional and kept at most 70 minutes (`?parcels=off` on the MCP address turns them off). Without an account, what you send is kept 30 days to fix errors (never the result). Details: https://tools.asn1click.com/doc/privacy.html

## License

The examples, test messages, Python client and configuration in this repository are under the [MIT License](LICENSE).
The license covers the contents of this repository only, not the asn1click service.

## About

asn1click is made by Maximiliano Bottazzi ([v2xnow.de](https://v2xnow.de)), who worked on V2X for ten years at DLR,
the German Aerospace Center, where he wrote the ASN.1 encoder behind asn1click. It is in beta and free.
