cfg = node.metadata.get('sshd', {})

files = {
    '/etc/ssh/sshd_config.d/10-hardening.conf': {
        'source': '10-hardening.conf',
        'content_type': 'mako',
        'context': {
            'pq_only_kex': cfg.get('pq_only_kex', True),
            'allow_users': cfg.get('allow_users', []),
            'allow_ed25519': cfg.get('allow_ed25519', True),
        },
        'mode': '0644',
        'needs': [
            'action:sshd_hostkey_p384',
        ],
        'triggers': [
            'action:sshd_reload',
        ],
    },
    # DSA is gone from OpenSSH 10; these 2022-era keys are unused leftovers.
    '/etc/ssh/ssh_host_dsa_key': {'delete': True},
    '/etc/ssh/ssh_host_dsa_key.pub': {'delete': True},
}

actions = {
    # Interim non-25519 host key (see 10-hardening.conf). The stock
    # ssh_host_ecdsa_key is P-256, so make a separate P-384 one.
    'sshd_hostkey_p384': {
        'command': "ssh-keygen -q -t ecdsa -b 384 -N '' -C \"root@$(hostname)\" -f /etc/ssh/ssh_host_ecdsa384_key",
        'unless': 'test -s /etc/ssh/ssh_host_ecdsa384_key',
    },
    # reload (not restart): existing sessions are untouched. If the new config
    # doesn't validate, remove it again so a later restart can't lock us out.
    'sshd_reload': {
        'command': (
            '/usr/sbin/sshd -t && systemctl reload ssh.service'
            ' || { rm -f /etc/ssh/sshd_config.d/10-hardening.conf; exit 1; }'
        ),
        'triggered': True,
    },
}
