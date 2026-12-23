# IPv4 Subnet Calculator

A small offline Python CLI for calculating IPv4 subnet boundaries. Uses the standard library and makes no network requests.

## Run

Requires Python 3.9 or later.

```bash
python3 subnet.py 192.168.1.25/24
python3 -m unittest -v
```

The output is JSON containing the network address, prefix, netmask, wildcard, broadcast, host range and address counts. Host bits are normalized. For /31 and /32, all addresses are counted as usable, following the standard library's host convention. The broadcast field is the last address in the block, including for /31 and /32 where it is not a conventional broadcast address.

## Scope

IPv4 only. No external services, accounts, branding or bundled third-party code. Distributed under the MIT License. See LICENSE.
