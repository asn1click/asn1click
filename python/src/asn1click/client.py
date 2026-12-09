"""A small client for the asn1click API (https://tools.asn1click.com/doc/api.html). Standard library only."""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Optional, Union

API_URL = "https://api.asn1click.com"
FORMATS = ("UPER", "WER", "JER", "XER")


class Error(Exception):
    """The API refused or failed the request. ``status`` is the HTTP status; ``details`` the JSON error body, if any
    (for a decode failure it has ``failurePath`` and ``failureBit``)."""

    def __init__(self, status: int, message: str, details: Optional[dict] = None):
        super().__init__(f"{status}: {message}")
        self.status = status
        self.message = message
        self.details = details or {}


@dataclass
class Result:
    """A conversion result: ``data`` is the output as text (UPER as ``uper:`` + hex, or JSON / XML); ``message`` the
    definition that was used (e.g. ``_Cam_v2_3``) and ``auto_detected`` whether it came from the ITS header."""

    data: str
    message: Optional[str] = None
    ref: Optional[str] = None
    auto_detected: bool = False
    compat: Optional[str] = None

    def json(self) -> Any:
        """``data`` parsed as JSON (for JER results)."""
        return json.loads(self.data)

    @property
    def hex(self) -> str:
        """``data`` without the ``uper:`` / ``wer:`` prefix (for UPER and WER results)."""
        return self.data.split(":", 1)[1] if ":" in self.data[:6] else self.data


def _fmt(value: str) -> str:
    v = value.upper()
    if v == "JSON":
        return "JER"
    if v == "XML":
        return "XER"
    if v not in FORMATS:
        raise ValueError(f"unknown format {value!r}: one of {', '.join(FORMATS)} (or JSON, XML)")
    return v


class Client:
    """Talks to the asn1click API.

    :param base_url: the API, ``https://api.asn1click.com`` by default
    :param token: optional bearer token (an asn1click session) to use your own modules and saved messages
    :param timeout: seconds per request
    """

    def __init__(self, base_url: str = API_URL, token: Optional[str] = None, timeout: float = 30.0,
                 user_agent: Optional[str] = None):
        from . import __version__
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.timeout = timeout
        self.user_agent = user_agent or f"asn1click-python/{__version__}"

    # ── conversions ────────────────────────────────────────────────────────────────────────────────────────────────

    def convert(self, payload: Union[str, bytes], to: str = "JER", from_: str = "UPER", ref: Optional[str] = None,
                compat: Optional[str] = None, binary: Optional[str] = None) -> Result:
        """Convert between UPER (hex or Base64), WER, JER (JSON) and XER (XML).

        :param payload: the input; ``bytes`` are sent as hex UPER
        :param ref: which definition (``CAM``, ``_Cam_v2_3``, ``_cam_v2_3:CAM``…); omit to auto-detect from the header
        :param compat: ``"asn1c"`` to encode like asn1c / Vanetza where they differ from X.691
        :param binary: ``"base64"`` to get UPER / WER output as Base64 instead of hex
        """
        if isinstance(payload, (bytes, bytearray)):
            payload = "uper:" + bytes(payload).hex()
        headers = {"X-From": _fmt(from_), "X-To": _fmt(to)}
        if ref:
            headers["X-Ref"] = ref
        if compat:
            headers["X-Compat"] = compat
        if binary:
            headers["X-Binary"] = binary
        return self._result(self._request("POST", "/convert", payload.encode(), headers))

    def decode(self, payload: Union[str, bytes], ref: Optional[str] = None, compat: Optional[str] = None) -> dict:
        """A UPER payload (hex, Base64 or bytes) as a dict (its JER form)."""
        return self.convert(payload, to="JER", from_="UPER", ref=ref, compat=compat).json()

    def encode(self, message: Union[Mapping, str], ref: str, from_: str = "JER", to: str = "UPER",
               compat: Optional[str] = None) -> str:
        """A message (a dict, or JSON / XML text) as UPER hex (no prefix). ``ref`` names its definition."""
        text = message if isinstance(message, str) else json.dumps(message)
        return self.convert(text, to=to, from_=from_, ref=ref, compat=compat).hex

    def generate(self, ref: str, format: str = "UPER", content: str = "MINIMAL",
                 set: Optional[Union[Mapping[str, Any], Iterable[str]]] = None) -> Union[str, dict]:
        """A new message of type ``ref`` (``CAM``, ``DENM``…).

        :param content: ``MINIMAL``, ``RANDOM`` or ``FULL``
        :param set: fields to set, as ``{"speed": "50 km/h"}`` or ``["speed=50 km/h", …]``
            (syntax: https://tools.asn1click.com/doc/messages.html)
        :return: UPER / WER as hex (no prefix), JER as a dict, XER as text
        """
        out = _fmt(format)
        body: dict = {"format": out, "content": content.upper()}
        if set:
            items = set.items() if isinstance(set, Mapping) else (s.split("=", 1) for s in set)
            body["overrides"] = [{"path": k.strip(), "value": str(v).strip()} for k, v in items]
        r = self._result(self._request("POST", "/generate", json.dumps(body).encode(),
                                       {"X-Ref": ref, "Content-Type": "application/json"}))
        return r.json() if out == "JER" else r.hex if out in ("UPER", "WER") else r.data

    def diagnose(self, payload: Union[str, bytes], ref: Optional[str] = None) -> dict:
        """Bit-by-bit breakdown of a UPER payload. A broken payload still returns what was decoded, with ``error``,
        ``failurePath`` and ``failureBit``."""
        if isinstance(payload, (bytes, bytearray)):
            payload = "uper:" + bytes(payload).hex()
        headers = {"X-From": "UPER"}
        if ref:
            headers["X-Ref"] = ref
        return json.loads(self._request("POST", "/diagnose", payload.encode(), headers)[0])

    # ── discovery ──────────────────────────────────────────────────────────────────────────────────────────────────

    def message_types(self) -> list:
        """The message types and the version each one uses by default."""
        return json.loads(self._request("GET", "/message-types")[0])

    def messages(self) -> list:
        """Every message (type + version) you can use."""
        return json.loads(self._request("GET", "/messages")[0])

    def modules(self) -> list:
        """The ASN.1 modules."""
        return json.loads(self._request("GET", "/modules")[0])

    # ── plumbing ───────────────────────────────────────────────────────────────────────────────────────────────────

    def _request(self, method: str, path: str, body: Optional[bytes] = None,
                 headers: Optional[Mapping[str, str]] = None):
        h = {"User-Agent": self.user_agent, "Accept": "*/*", **(headers or {})}
        if self.token:
            h["Authorization"] = f"Bearer {self.token}"
        req = urllib.request.Request(self.base_url + path, data=body, headers=h, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return r.read().decode("utf-8"), r.headers
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")
            try:
                details = json.loads(text)
                message = details.get("error") or text
            except ValueError:
                details, message = None, text.strip() or e.reason
            raise Error(e.code, message, details) from None

    @staticmethod
    def _result(resp) -> Result:
        text, headers = resp
        return Result(data=text.strip(), message=headers.get("X-Resolved-Message"),
                      ref=headers.get("X-Resolved-Ref"),
                      auto_detected=(headers.get("X-Auto-Detected") or "").lower() == "true",
                      compat=headers.get("X-Compat"))
