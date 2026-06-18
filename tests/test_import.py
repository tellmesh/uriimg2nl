def test_register_routes():
    from uriimg2nl import register
    from uri_control.edge.runtime import Runtime

    rt = Runtime(events_path="/tmp/uriimg2nl-events.jsonl")
    register(rt)
    patterns = [r.pattern for r in rt.routes]
    assert "img2nl://{host}/screen/command/capture-click" in patterns
    assert "img2nl://{host}/image/latest/command/click" in patterns
