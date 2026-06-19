# uriimg2nl

`img2nl://` capability pack for urisys-node — **eyes** in the KVM-URI pipeline:

```text
screen:// / img2nl://  →  him://  (click / type)
```

Wraps [img2nl](https://github.com/wronai/img2nl) when installed (`pip install uriimg2nl[real]` or `img2nl[analyze]`).

## Routes

| URI | Action |
|-----|--------|
| `img2nl://{host}/screen/command/capture-click` | Capture monitor → detect UI target → optional click |
| `img2nl://{host}/image/latest/command/click` | Click on label/text in latest kvm/screen PNG |

## Install on slave

```bash
pip install img2nl[analyze] uriimg2nl
urisys node serve   # or POST /uri/pack {"pack":"img2nl"}
```

## Ekosystem TellMesh

Orchestrator: **[urisys](https://github.com/tellmesh/urisys)** · Mapa: **[MESH.md](https://github.com/tellmesh/urisys/blob/main/docs/MESH.md)** · Model: **[ECOSYSTEM.md](https://github.com/tellmesh/urisys/blob/main/docs/ECOSYSTEM.md)**

| Pole | Wartość |
|------|---------|
| **Warstwa** | Capability pack |
| **Scheme** | `img2nl://` |
| **Zależność** | `uricontrol>=0.1.8` |

Runtime edge: **`uri_control.edge`** w pakiecie **`uricontrol`** (legacy PyPI `uricore` / `urisysedge` usunięty 2026-06).
Resolver intencji: **`uriresolver`** (`uri_resolver`) + transport w **`uritransport`**; policy gate: **`uriguard`** (`uri_guard`).

<!-- end-ecosystem -->
