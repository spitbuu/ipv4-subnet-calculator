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

## Examples

```bash
python3 subnet.py 10.0.0.1/31
python3 subnet.py 10.0.0.9/32
```

Invalid input exits with status 2 and prints an error to stderr. The CLI
accepts IPv4 addresses and CIDR networks supported by Python's
`ipaddress.IPv4Network`.

## Development

Run the complete test suite without installing dependencies.

```bash
python3 -m unittest discover -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.

## Practical example

To plan a /27 subnet around `172.16.0.37`, run:

```bash
python3 subnet.py 172.16.0.37/27
```

The network is `172.16.0.32/27`, with usable hosts
`172.16.0.33` through `172.16.0.62` and 30 usable addresses.
The last address is `172.16.0.63`. JSON output can be consumed by scripts.

The calculator describes one IPv4 block at a time. It does not scan networks,
allocate addresses or validate whether a subnet is available in your network.
