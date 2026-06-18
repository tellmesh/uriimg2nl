from __future__ import annotations

from importlib.resources import as_file

from uri_control import CapabilityRegistry

import uriimg2nl


def test_manifest_loads():
    with as_file(uriimg2nl.manifest_path()) as path:
        registry = CapabilityRegistry.from_manifest_files([path])
    assert registry.manifests[0].scheme == "img2nl"
    assert len(registry.routes) == 3


def test_manifest_matches_routes():
    from uri_control.edge.runtime import Runtime

    rt = Runtime()
    uriimg2nl.register(rt)
    patterns = {route.pattern for route in rt.routes}
    assert "img2nl://{host}/image/latest/query/targets" in patterns
