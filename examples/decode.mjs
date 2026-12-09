// Decode a UPER payload with the asn1click API. Node 18+ (built-in fetch) or any browser.
//   node decode.mjs 0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800
const API = "https://api.asn1click.com";

async function convert(payload, to = "JER", ref) {
  const headers = { "X-From": "UPER", "X-To": to };
  if (ref) headers["X-Ref"] = ref; // omit to auto-detect from the ITS header
  const r = await fetch(`${API}/convert`, { method: "POST", headers, body: payload });
  if (!r.ok) throw new Error(`${r.status}: ${await r.text()}`);
  return { body: await r.text(), version: r.headers.get("X-Resolved-Message") };
}

const payload = process.argv[2] ??
  "0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800";
const { body, version } = await convert(payload);
const message = JSON.parse(body);
console.log("version:", version);
console.log("station:", message.header.stationId);
console.log(JSON.stringify(message, null, 2));
