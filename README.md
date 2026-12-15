# lajov

lajov validates JSON Web Tokens for header typ and reports problems in a stable, sortable format.

Header typ checks for JSON Web Tokens (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/lajov/releases)
- [Wiki](https://github.com/tahuq/lajov/wiki)

## Setup

```sh
pip install git+https://github.com/tahuq/lajov
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m lajov sample.jwt
```

From code:

```python
from main import run

code = run(["--apply", "sample.jwt"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--first N` | check only the first N tokens |
| `--apply` | write fixes to a new file |
| `--stop` | halt after the first failing check |

## The problem

Edge cases drive this project. Example one: alg none must be rejected, or anyone can forge a token. Example two: exp, nbf and iat are seconds since the epoch, not milliseconds.

## Checks

- Clock skew between issuer and verifier needs a small leeway.
- Base64url drops padding, so standard base64 decoders may fail.
- The payload is only encoded, not encrypted, unless it is a JWE.
- HS256 and RS256 confusion lets a public key be used as an HMAC secret.

## Common questions

**Does it touch the original JSON Web Tokens?**
Never. Fixes, if requested, go to a new file.

**Same input, same output?**
Yes, byte for byte.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Alg none must be rejected, or anyone can forge a token. Exp, nbf and iat are seconds since the epoch, not milliseconds. Clock skew between issuer and verifier needs a small leeway. Base64url drops padding, so standard base64 decoders may fail. The payload is only encoded, not encrypted, unless it is a JWE. HS256 and RS256 confusion lets a public key be used as an HMAC secret.

## Example run

```
[OK] lajov token=1 alg none must be rejected, or anyone can forge a token
[OK] lajov token=2 exp, nbf and iat are seconds since the epoch, not millisecon
[WARN] lajov token=3 clock skew between issuer and verifier needs a small leeway
[WARN] lajov token=4 base64url drops padding, so standard base64 decoders may fai
[FIXABLE] lajov token=5 the payload is only encoded, not encrypted, unless it is a J
[WARN] lajov token=6 HS256 and RS256 confusion lets a public key be used as an HM
[FIXABLE] lajov token=7 alg none must be rejected, or anyone can forge a token
[OK] lajov token=8 exp, nbf and iat are seconds since the epoch, not millisecon
[OK] lajov token=9 clock skew between issuer and verifier needs a small leeway
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Results on stdout, errors on stderr. Unclear input is flagged rather than interpreted. Fails closed; options open it up.

## Releases

- No release yet.
