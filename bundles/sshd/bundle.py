"""
Hardened OpenSSH server: post-quantum hybrid key exchange only, AEAD ciphers,
Ed25519 keys only, public-key auth only.

Requires OpenSSH >= 9.9 on the server (for mlkem768x25519-sha256); clients need
>= 9.0 (sntrup761x25519) or >= 9.9 (mlkem768x25519).

Optional metadata:
  - sshd/pq_only_kex: Offer only PQ-hybrid KEX (default: True). Set False to
    also allow classical curve25519 for old clients.
  - sshd/allow_users: List of users allowed to log in (default: no restriction).

Example metadata:
    'sshd': {
        'pq_only_kex': True,
        'allow_users': ['zellyn'],
    }
"""
