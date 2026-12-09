"""Tests against a local fake API (no network)."""
import io
import json
import threading
import unittest
from contextlib import redirect_stderr, redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer

import asn1click
from asn1click import Client, Error
from asn1click.cli import main

CAM_JSON = {"header": {"protocolVersion": 2, "messageId": 2, "stationId": 1234}, "cam": {}}


class Fake(BaseHTTPRequestHandler):
    seen = []

    def log_message(self, *a):
        pass

    def _send(self, status, body, ctype="application/json", headers=None):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        Fake.seen.append(("GET", self.path, dict(self.headers), b""))
        if self.path == "/message-types":
            self._send(200, json.dumps([{"name": "CAM", "default": "_Cam_v2_3", "effective": "_Cam_v2_3",
                                         "summary": "Cooperative Awareness Message"}]))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        Fake.seen.append(("POST", self.path, dict(self.headers), body))
        resolved = {"X-Resolved-Message": "_Cam_v2_3", "X-Resolved-Ref": "_cam_v2_3:CAM", "X-Compat": "standard"}
        if self.path == "/convert":
            if body.startswith(b"uper:02ff"):
                return self._send(400, json.dumps({"error": "payload too short", "failurePath": "header.stationId",
                                                   "failureBit": 16}))
            to = self.headers["X-To"]
            if to == "JER":
                return self._send(200, json.dumps(CAM_JSON),
                                  headers={**resolved, "X-Auto-Detected": "true" if "X-Ref" not in self.headers else "false"})
            return self._send(200, "uper:0202000004d2\n", "text/plain", resolved)
        if self.path == "/generate":
            fmt = json.loads(body)["format"]
            if fmt == "JER":
                return self._send(200, json.dumps(CAM_JSON), headers=resolved)
            return self._send(200, "uper:0202aa", "text/plain", resolved)
        if self.path == "/diagnose":
            return self._send(200, json.dumps({"payloadBits": 16, "decodedBits": 16, "constraintViolations": 0,
                                               "entries": [{"start": 0, "end": 8, "path": "CAM.header.protocolVersion",
                                                            "bits": "00000010", "value": "2"}]}))
        self._send(404, json.dumps({"error": "unknown"}))


class ClientTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"
        cls.client = Client(base_url=cls.url)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        Fake.seen.clear()

    def test_decode_auto_detect(self):
        self.assertEqual(self.client.decode("0202000004d2")["header"]["stationId"], 1234)
        method, path, headers, body = Fake.seen[0]
        self.assertEqual((path, headers["X-From"], headers["X-To"]), ("/convert", "UPER", "JER"))
        self.assertNotIn("X-Ref", headers)
        self.assertTrue(headers["User-Agent"].startswith("asn1click-python/"))
        self.assertEqual(body, b"0202000004d2")

    def test_convert_result_metadata(self):
        r = self.client.convert(bytes.fromhex("0202000004d2"), to="json")
        self.assertEqual((r.message, r.ref, r.auto_detected), ("_Cam_v2_3", "_cam_v2_3:CAM", True))
        self.assertEqual(Fake.seen[0][3], b"uper:0202000004d2")

    def test_encode_dict_to_hex(self):
        self.assertEqual(self.client.encode(CAM_JSON, ref="CAM"), "0202000004d2")
        _, _, headers, body = Fake.seen[0]
        self.assertEqual((headers["X-From"], headers["X-To"], headers["X-Ref"]), ("JER", "UPER", "CAM"))
        self.assertEqual(json.loads(body), CAM_JSON)

    def test_generate_with_fields(self):
        self.assertEqual(self.client.generate("CAM", content="random", set=["speed=50 km/h"]), "0202aa")
        body = json.loads(Fake.seen[0][3])
        self.assertEqual(body, {"format": "UPER", "content": "RANDOM",
                                "overrides": [{"path": "speed", "value": "50 km/h"}]})
        self.assertEqual(self.client.generate("CAM", format="json", set={"stationType": "passengerCar"}), CAM_JSON)

    def test_error_has_failure_details(self):
        with self.assertRaises(Error) as ctx:
            self.client.decode("uper:02ff")
        self.assertEqual(ctx.exception.status, 400)
        self.assertEqual(ctx.exception.details["failureBit"], 16)

    def test_bad_format(self):
        with self.assertRaises(ValueError):
            self.client.convert("00", to="BER")

    def test_token_header(self):
        Client(base_url=self.url, token="t0k").message_types()
        self.assertEqual(Fake.seen[0][2]["Authorization"], "Bearer t0k")

    def test_cli(self):
        def run(*argv):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["--api", self.url, *argv])
            return code, out.getvalue(), err.getvalue()

        code, out, err = run("decode", "0202000004d2")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["header"]["stationId"], 1234)
        self.assertIn("auto-detected as _Cam_v2_3", err)
        self.assertEqual(run("encode", json.dumps(CAM_JSON), "--ref", "CAM", "-q")[1].strip(), "0202000004d2")
        self.assertEqual(run("generate", "CAM", "--random", "--set", "speed=50 km/h")[1].strip(), "0202aa")
        self.assertIn("CAM.header.protocolVersion = 2", run("diagnose", "0202")[1])
        self.assertIn("_Cam_v2_3", run("types")[1])
        code, _, err = run("decode", "uper:02ff")
        self.assertEqual(code, 1)
        self.assertIn("header.stationId (bit 16)", err)

    def test_module_level_helpers(self):
        self.assertTrue(callable(asn1click.decode) and asn1click.__version__)


if __name__ == "__main__":
    unittest.main()
