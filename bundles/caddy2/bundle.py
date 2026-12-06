"""
Caddy 2 web server with automatic HTTPS.

Installs and configures Caddy 2 as a reverse proxy with automatic TLS certificate management.

Required metadata:
  - caddy2/sites: Dictionary of site configurations
    Each site should have:
      - domain: The domain name
      - proxy_to: Where to proxy requests (e.g., 'localhost:3000')
      - email: Email for Let's Encrypt (optional, for cert notifications)

Optional metadata:
  - caddy2/tls/protocols: Caddy `protocols` value (default: 'tls1.3')
  - caddy2/tls/curves: list of key exchanges (default: ['x25519mlkem768', 'x25519']).
    Use ['x25519mlkem768'] for post-quantum-only (breaks non-PQ browsers).

Caddy comes from the upstream repo (dl.cloudsmith.io), not Ubuntu universe:
Ubuntu 26.04's caddy 2.6.2 can't do post-quantum key exchange.

Example metadata:
    'caddy2': {
        'sites': {
            'trifling': {
                'domain': 'trifling.org',
                'proxy_to': 'localhost:3000',
                'email': 'admin@example.com',
            },
        },
    }
"""
