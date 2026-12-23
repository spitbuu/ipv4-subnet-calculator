"""Calculate IPv4 subnet boundaries using the Python standard library."""
import argparse
import ipaddress
import json


def calculate(cidr):
    """Return subnet information for an IPv4 address or network in CIDR notation."""
    network = ipaddress.IPv4Network(cidr, strict=False)
    if network.prefixlen >= 31:
        first, last = network.network_address, network.broadcast_address
    else:
        first = network.network_address + 1
        last = network.broadcast_address - 1
    return {
        "network": str(network.network_address),
        "prefix": network.prefixlen,
        "netmask": str(network.netmask),
        "wildcard": str(network.hostmask),
        "broadcast": str(network.broadcast_address),
        "first_host": str(first),
        "last_host": str(last),
        "total_addresses": network.num_addresses,
        "usable_addresses": network.num_addresses if network.prefixlen >= 31 else network.num_addresses - 2,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cidr", help="IPv4 address or network, e.g. 192.168.1.25/24")
    args = parser.parse_args()
    try:
        result = calculate(args.cidr)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
