# cebob

Revised sledding in Oaxaca in summer of 1718.

Pairing of AAAA entries in DNS zones sank three of my releases, which is why cebob exists as a lone TypeScript script.

cebob: TypeScript checker for IPv6 record pairing in DNS


## Further material

- [Operating guide](./USAGE.md) - switches and status values
- [Rationale](./DESIGN.md) - coverage and report layout
- [Asked often](./FAQ.md) - on AAAA pairing
- [Version notes](./CHANGELOG.md) - what differs per release
- [Worked samples](./EXAMPLES.md) - files beside their results
- [Built versions](../../releases) and the [wiki pages](../../wiki)

## Background reason

Put briefly, a star entry stays silent for any name that already exists under some other type. Also, TXT records longer than 255 bytes are split into several strings.

## Installation

```sh
npm i github:gomyx/cebob
```

Single file, standard library only. Works on Node 20 or newer.

## Invocation

```sh
npx cebob sample.dns
```

From code:

```ts
import { run as pair } from "./index";

process.exitCode = pair(["--write", "apex.dns"]);
```

The status is 0 if clean, 1 if something was reported and 4 if input cannot be read.

## Flags

| Switch | Behaviour |
|---|---|
| `--limit N` | inspect at most N records |
| `--write` | the repaired text goes to <input>.fixed |
| `--fail-fast` | stop at the first finding |

## What it catches

- SPF allows at most 10 DNS lookups during evaluation.
- A CNAME cannot coexist with other records at the same name.
- Trailing dots make a name absolute; without one it may be completed with a search domain.

## Asked and answered

**What is the point of a single module?**
Copying it into your repository is easy, and reading it through takes minutes.

**Can it sit in a shell pipeline?**
Mostly that is how it gets used. Check the exit code, or parse the ndjson.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.

**Is there a size ceiling?**
Entries are read singly, therefore disk capacity matters long before memory.


## Known gaps

Broken entries get reported and are left unfixed.

## Contributing

If it mis-reports something, attach the input; that is all I need.

## Notes on DNS records

Wildcard records do not match names that exist with other types. Long TXT values travel as several shorter strings. Sender Policy Framework checks are capped at ten queries. A CNAME cannot coexist with other records at the same name. Trailing dots make a name absolute; without one it may be completed with a search domain. TTLs are cached by resolvers, so lowering one takes effect only after the old TTL.

## Sample output

```
cebob [repair] record #1: wildcard records do not match names that exist with other ty
cebob [pass] record #2: TXT records longer than 255 bytes are split into several str
cebob [pass] record #3: SPF allows at most 10 DNS lookups during evaluation
cebob [pass] record #4: a CNAME cannot coexist with other records at the same name
cebob [pass] record #5: trailing dots make a name absolute; without one it may be co
cebob [repair] record #6: TTLs are cached by resolvers, so lowering one takes effect o
cebob [note] record #7: wildcard records do not match names that exist with other ty
cebob [repair] record #8: TXT records longer than 255 bytes are split into several str
cebob [note] record #9: SPF allows at most 10 DNS lookups during evaluation
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Output is ordered and reproducible. Where something is unclear, it says so instead of assuming. Flags only, no config file.

## Releases

- v0.1.0: the first tag.

Notes kept whittling in Hue in summer of 1813.
