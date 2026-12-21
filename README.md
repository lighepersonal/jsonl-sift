# jsonl-sift

Select JSON Lines records by the exact value of a field.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`events.jsonl`**

```text
{"id": 1, "ready": 1}
{"id": 2, "ready": true}
```

```sh
cd examples
python3 ../cli.py events.jsonl ready true
```

```text
{"id": 2, "ready": true}
```

The value must be JSON. Strings therefore take both JSON quotes and shell quoting. Missing fields never match, even when the requested value is null. Malformed records report their line number and stop the stream.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
