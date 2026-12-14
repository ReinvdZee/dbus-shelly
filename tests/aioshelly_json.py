"""Replacement for aioshelly/json.py that uses the stdlib json instead of orjson,
as Venus OS does (meta-victronenergy, python3-aioshelly/0001-use-the-json-module-of-
the-standard-library-instead-of-orjson.patch). That patch is against aioshelly 12.0.0;
json_bytes was added in 13.x. CI copies this file over the installed one; see
.github/workflows/main.yml."""

import json
from typing import Any

JSONDecodeError = json.JSONDecodeError
json_loads = json.loads


def json_encoder_default(obj: Any) -> Any:
	"""Convert objects."""
	if isinstance(obj, set | tuple):
		return list(obj)
	raise TypeError


def json_dumps(data: Any) -> str:
	"""Dump json string."""
	return json.dumps(
		data,
		ensure_ascii=False,
		separators=(",", ":"),
		default=json_encoder_default,
	)


def json_bytes(data: Any) -> bytes:
	"""Dump json bytes."""
	return json_dumps(data).encode("utf-8")
