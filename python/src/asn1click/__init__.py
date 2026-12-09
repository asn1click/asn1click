"""asn1click: decode, encode, generate and debug ASN.1 messages with the asn1click API.

    >>> import asn1click
    >>> cam = asn1click.decode("0202000004d200000059ca02160d929e71000000000030d40000000002b6800000028003ff01fff800")
    >>> cam["header"]["stationId"]
    1234
"""
from .client import API_URL, Client, Error, Result

__version__ = "0.1.0"
__all__ = ["API_URL", "Client", "Error", "Result", "convert", "decode", "encode", "generate", "diagnose",
           "message_types", "__version__"]

_default = None


def _client() -> Client:
    global _default
    if _default is None:
        _default = Client()
    return _default


def convert(payload, to="JER", from_="UPER", ref=None, **kw) -> Result:
    """Any encoding to any other; see :meth:`Client.convert`."""
    return _client().convert(payload, to=to, from_=from_, ref=ref, **kw)


def decode(payload, ref=None, **kw) -> dict:
    """A UPER payload (hex or Base64) as a dict; see :meth:`Client.decode`."""
    return _client().decode(payload, ref=ref, **kw)


def encode(message, ref, **kw) -> str:
    """A dict (or JSON/XML text) as UPER hex; see :meth:`Client.encode`."""
    return _client().encode(message, ref, **kw)


def generate(ref, **kw):
    """A new message; see :meth:`Client.generate`."""
    return _client().generate(ref, **kw)


def diagnose(payload, ref=None, **kw) -> dict:
    """Bit-by-bit breakdown of a UPER payload; see :meth:`Client.diagnose`."""
    return _client().diagnose(payload, ref=ref, **kw)


def message_types() -> list:
    """The message types (CAM, DENM, …) and the version each one uses by default."""
    return _client().message_types()
