"""
Default-deny host firewall in its own nftables table (coexists with tailscale).

STAGED, NOT ASSIGNED to any node yet: review, then add 'nftables' to the node's
bundles. Always allowed: established, loopback, tailscale0, ICMP, DHCP, UDP 41641.

Metadata:
  - nftables/lan_cidr: LAN source range (default 192.168.7.0/24)
  - nftables/lan_rules: rules applied only to LAN sources (default: ssh)
  - nftables/public_rules: rules for any source

Example metadata for lenovo:
    'nftables': {
        'lan_rules': [
            'tcp dport 22 accept',
            'udp dport 7551 accept',          # minecraft LAN discovery
        ],
        'public_rules': [
            'tcp dport { 80, 443 } accept',   # caddy
            'udp dport 443 accept',           # caddy HTTP/3
            'tcp dport 19132 accept',         # minecraft NetherNet signaling
            'udp dport 19132 accept',         # minecraft gameplay
        ],
    }
"""
