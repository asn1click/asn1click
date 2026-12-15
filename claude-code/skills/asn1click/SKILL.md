---
name: asn1click
description: Work with ASN.1-encoded messages, especially ETSI V2X / C-ITS (CAM, DENM, CPM, MAPEM, SPATEM, IVIM, SREM, SSEM, VAM), through the asn1click MCP tools. Use when the user pastes a UPER payload (hex or Base64) to decode, asks what a V2X message says, wants a test message generated or changed, needs to convert between UPER, JSON (JER) and XML (XER), or asks why a payload fails to decode.
---

# asn1click: ASN.1 and V2X messages

The asn1click MCP server (bundled with this plugin) decodes, encodes, generates and explains ASN.1 messages. Its
tools answer JSON: `data` is the message in the requested format, `apl` the touched fields in physical values, and
`version` how people name the version used: say that version to the user, not the internal message id.

## Recipes

**Decode a payload** ("what does this say?")
1. `read` with the payload (hex or Base64; the type and version are auto-detected from the ITS header). It answers in
   physical values: speed in km/h, positions in degrees, names instead of numbers.
2. For the raw JSON, `convert` to JER.

**A payload fails to decode**
1. `diagnose` it: a bit-level breakdown that shows the field being read and the bit where it breaks.
2. Explain the field that failed (`get_element` for its definition) and the likely cause: a truncated payload, a
   different version, or an encoder that differs from X.691 (try `compat: asn1c` for asn1c / Vanetza output).

**Generate a message**
1. For specific fields, call `describe` with the type first: it lists the fields you can set, their units and values.
2. `generate` with APL commands such as `speed=50 km/h`, `stationType=passengerCar`; `minimal`, `random` or `full`
   for the rest. Return the UPER the user asked for.

**Change a message**: `modify` with the payload and the commands; the rest stays as it was.

**Check a message**: `validate`.

**Explore the schema**: `list_messages` / `list_message_versions` (types and versions), `search_elements`,
`get_element`, `find_paths` (where a field or CHOICE alternative is in a message).

**Their own ASN.1**: `upload_module` checks the user's module files, `confirm_upload` stores them once the user agrees.

## Good to know

- Payloads go to the asn1click service, which does not store them, except parcels (optional, kept up to an hour or
  less, https://tools.asn1click.com/doc/parcels.html): use none if the user says no. For confidential captures, suggest the web tools
  (https://tools.asn1click.com) instead of pasting them into the chat.
- Bugs or wishes for asn1click: `send_feedback` (show the user the text first), or
  https://github.com/asn1click/asn1click/issues.
