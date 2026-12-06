nodes = {
    'katespi1': {
        'hostname': 'ubuntu@katespi1',
        'groups': {'katespi', 'k3s'},
        'bundles': {'k3sconfig'},
        'metadata': {
            'k3s': {
                'server': True,
            },
            'k3sconfig': {
                'email': 'zellyn@gmail.com',
            },
        },
    },
    'katespi2': {
        'hostname': 'ubuntu@katespi2',
        'groups': {'katespi', 'k3s'},
    },
    'katespi3': {
        'hostname': 'ubuntu@katespi3',
        'groups': {'katespi', 'k3s'},
    },
    'katespi4': {
        'hostname': 'ubuntu@katespi4',
        'groups': {'katespi', 'k3s'},
    },
    'pizero': {
        'hostname': 'pi@100.78.213.45',
        'groups': {'raspi'},
    },
    'casepi': {
        'hostname': 'ubuntu@100.106.232.102',
        'groups': {'ubuntu'},
    },
    'lenovo': {
        'hostname': '100.76.94.91',
        'username': 'zellyn',
        'groups': {'ubuntu'},
        'bundles': [
            'backups',
            'ddclient',
            'caddy2',
            'disabled-services',
            'ssh-agent',
            'sshd',
            'systemd',
            'trifling',
        ],
        'metadata': {
            # vsftpd: plaintext FTP with writable local-user logins; last used
            # from the LAN in Mar 2026. Use sftp (part of sshd) instead.
            'disabled-services': ['vsftpd.service'],
            'sshd': {
                'pq_only_kex': True,
                'allow_users': ['zellyn'],
            },
            'backups': {
                'external_uuid': 'c690eaa6-a19e-43d5-886f-c468a738ddc9',
                'external_mount': '/mnt/external',
                'minecraft_source': '/home/zellyn/minecraftbe/survivalone/backups',
                'trifling_source': '/opt/trifling/data',
            },
            'ddclient': {
                'login': 'token',
                'protocol': 'cloudflare',
                'password': 'encrypt$gAAAAABo6sk_Vt16GqniEc79YjDV8t_vHwJjRTPK4W1Z2hP0kWa3Frav15kszt3i3y8eV0VGDBPXlivgWhFZQQ-EXaMMV9ZyQZViMZUOHf2fxoRcd3fGrCbYBpQ2RNaXq-usR3BBdyAg',
                'zones': [
                    {
                        'zone': 'greenseptember.com',
                        'records': 'minecraft.greenseptember.com',
                    },
                    {
                        'zone': 'trifling.org',
                        'records': 'trifling.org',
                    },
                ],
            },
            'caddy2': {
                'sites': {
                    'trifling': {
                        'domain': 'trifling.org',
                        'proxy_to': '127.0.0.1:3000',
                        'email': 'zellyn@gmail.com',
                    },
                },
            },
            'trifling': {
                'git_sha': '48fa784fa251e683c24c975f7af88a48485a7939',
                'google_client_id': 'encrypt$gAAAAABo9v1JCr5PW6Ur7lGMxlwUhzqDdblmKXH9bj89pj1Bz10wLjbVjbS6d125fRFvSnP6Qd55oxADv37xD5QnamVqJdLqeCSg4z5lGkfDEHctUzgORrFiBKKp4fHhaXQsGOdQzeZCPPza2D0h3Y50WTCiMsb36mY5mEaSa2E17l6pIirijMA=',
                'google_client_secret': 'encrypt$gAAAAABo9v0i1Or6_mor0ZcIiaoeXp-JsRAH_6G8li5xR4yHQVibiEukYIyiuXI6e-C29y2liHxumNiTg_-mvM5C2LmU-d7r50SLm51ClQnl3JIHkigto7lSquGa0ywwZQec80Fb6-UT',
                'oauth_redirect_url': 'https://trifling.org/auth/callback',
                'port': 3000,
            },
        },
    },
}
