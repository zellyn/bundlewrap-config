# Services that should not be running on this node. Stopped and disabled, not
# purged, so their config stays around if one is ever needed again.
svc_systemd = {
    name: {
        'running': False,
        'enabled': False,
    }
    for name in node.metadata.get('disabled-services', [])
}
