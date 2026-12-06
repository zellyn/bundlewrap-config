tls_cfg = node.metadata.get('caddy2', {}).get('tls', {})

# Ubuntu 26.04 ships caddy 2.6.2 (universe, 2022), which hard-codes classical
# X25519/P-256 key exchange and gets no guaranteed security updates. Use the
# upstream Caddy repo instead: 2.10+ does X25519MLKEM768.
# Key fingerprint: 6576 0C51 EDEA 2017 CEA2  CA15 155B 6D79 CA56 EA34
# (https://caddyserver.com/docs/install#debian-ubuntu-raspbian)
CADDY_KEYRING = '/usr/share/keyrings/caddy-stable-archive-keyring.gpg'

pkg_apt = {
    'caddy': {
        'needs': [
            'file:/etc/apt/sources.list.d/caddy-stable.list',
        ],
    },
}

files = {
    CADDY_KEYRING: {
        'source': 'caddy-stable-archive-keyring.gpg',
        'content_type': 'binary',
        'mode': '0644',
    },
    '/etc/apt/sources.list.d/caddy-stable.list': {
        'content': (
            '# Managed by bundlewrap\n'
            f'deb [signed-by={CADDY_KEYRING}] '
            'https://dl.cloudsmith.io/public/caddy/stable/deb/debian any-version main\n'
        ),
        'mode': '0644',
        'needs': [
            f'file:{CADDY_KEYRING}',
        ],
        'triggers': [
            'action:apt-update',
        ],
    },
    # Let unattended-upgrades pick up Caddy security releases too.
    '/etc/apt/apt.conf.d/52unattended-upgrades-caddy': {
        'content': (
            '// Managed by bundlewrap\n'
            'Unattended-Upgrade::Origins-Pattern {\n'
            '      "origin=cloudsmith/caddy/stable";\n'
            '};\n'
        ),
        'mode': '0644',
    },
    '/etc/caddy/Caddyfile': {
        'content_type': 'mako',
        'context': {
            'tls_protocols': tls_cfg.get('protocols', 'tls1.3'),
            'tls_curves': tls_cfg.get('curves', ['x25519mlkem768', 'x25519']),
        },
        'mode': '0644',
        'needs': [
            'action:caddy_upgrade',
        ],
        'triggers': [
            'action:caddy_validate_and_restart',
        ],
    },
}

actions = {
    # pkg_apt only ensures "installed"; move off Ubuntu's 2.6.2 explicitly.
    'caddy_upgrade': {
        'command': 'DEBIAN_FRONTEND=noninteractive apt-get install -y -o Dpkg::Options::=--force-confold caddy',
        'unless': (
            'dpkg --compare-versions '
            '"$(dpkg-query -W -f=\'${Version}\' caddy)" ge 2.10'
        ),
        'needs': [
            'pkg_apt:caddy',
            'action:apt-update',
        ],
    },
    'caddy_validate_and_restart': {
        'command': (
            'caddy validate --adapter caddyfile --config /etc/caddy/Caddyfile'
            ' && systemctl restart caddy.service'
        ),
        'triggered': True,
    },
}

svc_systemd = {
    'caddy.service': {
        'needs': [
            'action:caddy_upgrade',
            'file:/etc/caddy/Caddyfile',
        ],
    },
}
