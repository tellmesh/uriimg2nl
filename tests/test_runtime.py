from __future__ import annotations

from uri_control.edge.runtime import Runtime

import uriimg2nl


def test_targets_latest_dry_run():
    rt = Runtime()
    uriimg2nl.register(rt)
    res = rt.call(
        "img2nl://local/image/latest/query/targets",
        {},
        {"params": {"host": "local"}, "dry_run": True},
    )
    assert res["ok"]
    assert res["result"]["dry_run"] is True


def test_capture_click_mock():
    rt = Runtime()
    uriimg2nl.register(rt)
    res = rt.call(
        "img2nl://local/screen/command/capture-click",
        {"click_target": "OK"},
        {"approved": True, "params": {"host": "local"}, "dry_run": True},
    )
    assert res["ok"]
    assert res["result"]["driver"] == "mock"
