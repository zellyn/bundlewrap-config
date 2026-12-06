cfg = node.metadata.get('nftables', {})

pkg_apt = {
    'nftables': {},
}

files = {
    '/etc/nftables.d/host-filter.nft': {
        'source': 'lenovo-filter.nft',
        'content_type': 'mako',
        'context': {
            'lan_cidr': cfg.get('lan_cidr', '192.168.7.0/24'),
            'lan_rules': cfg.get('lan_rules', ['tcp dport 22 accept']),
            'public_rules': cfg.get('public_rules', []),
        },
        'mode': '0644',
        'needs': ['pkg_apt:nftables'],
        'triggers': ['action:nft_load'],
    },
    '/etc/systemd/system/host-filter.service': {
        'content': (
            '# Managed by bundlewrap\n'
            '[Unit]\n'
            'Description=Host packet filter (nftables)\n'
            'Wants=network-pre.target\n'
            'Before=network-pre.target\n'
            '\n'
            '[Service]\n'
            'Type=oneshot\n'
            'RemainAfterExit=yes\n'
            'ExecStart=/usr/sbin/nft -f /etc/nftables.d/host-filter.nft\n'
            'ExecStop=/usr/sbin/nft delete table inet host_filter\n'
            '\n'
            '[Install]\n'
            'WantedBy=multi-user.target\n'
        ),
        'triggers': ['action:systemd-reload'],
    },
}

actions = {
    # `nft -c` checks syntax first; nothing is loaded if it fails.
    'nft_load': {
        'command': (
            'nft -c -f /etc/nftables.d/host-filter.nft'
            ' && systemctl restart host-filter.service'
        ),
        'triggered': True,
    },
}

svc_systemd = {
    'host-filter.service': {
        'needs': [
            'file:/etc/systemd/system/host-filter.service',
            'file:/etc/nftables.d/host-filter.nft',
        ],
    },
}
