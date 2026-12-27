<p align="center">
  <img src="assets/jogbridge.png" alt="" width="72">
</p>
<h1 align="center">JogBridge Controller Packs</h1>
<p align="center"><strong>English</strong> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a></p>
<p align="center">Hardware definitions for the JogBridge desktop app.</p>
<p align="center">
  <a href="#catalog">Catalog</a> ·
  <a href="#build-a-pack">Build a pack</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=01-controller.yml">Request a controller</a> ·
  <a href="https://github.com/JogBridge/community/issues/new?template=03-hardware-test.yml">Share a hardware test</a>
</p>

A pack tells JogBridge where each control sits, which input it sends, and which LEDs the app can drive. Keyboard shortcuts, macros and app-specific bindings belong to the user’s local profile.

## Catalog

JogBridge includes [105 controller layouts](https://jogbridge.riyo.me/?lang=en#controllers). The four definitions below are available in this repository.

| Controller | Protocol | Controls | Verification |
| --- | --- | ---: | --- |
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 | Partial hardware testing |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 | Simulated input and output |
| [Pioneer DJ DDJ-FLX4](packs/flx4) | MIDI | 80 | Simulated input and output |
| [Numark Mixstream Pro](packs/mixstream) | MIDI | 67 | Simulated input and output |

The S2 MK1 was detected on Windows and returned input snapshots. Its driver accepted an output report. Visible lighting and physical control movement still need confirmation. The other three packs have been tested with simulated data. Each pack’s `capabilities.json` records its verification status.

![Physical layout editor with a controller, dimensions and measurement controls](assets/physical-layout.png)

### Install a pack

The four models above come with JogBridge. To try a new definition, download and extract this repository, open **Pack editor → Import**, then select the folder containing `manifest.json`. Test with **Virtual device** before selecting a physical input. JogBridge rejects duplicate IDs. Choose **Save copy** when editing a bundled pack.

## Build a pack

Start with the [two-control MIDI example](examples/two-controls) or choose your input in JogBridge and use **Arrange controls**. The example uses a pad on channel 1, note 36, and a knob on channel 1, CC 19. It has no hardware outputs.

| File | Purpose |
| --- | --- |
| `manifest.json` | Identity, version, license, transport and device matching |
| `layout.json` | Chassis and part dimensions in mm, movement, hit areas and artwork paths |
| `inputs.json` | MIDI aliases, relative controls, CC pairs or HID report fields |
| `outputs.json` | Confirmed LED and meter addresses. Use `{}` for an input-only pack. |
| `capabilities.json` | Device capabilities and verification status |
| `assets/` | Optional pack-specific images. The app also supplies shared parts. |

Coordinates start at the upper left. Each control has a centre at `x, y`, a width and height in `w, h` and a clockwise rotation in degrees. The top-level `height` is front-to-back depth. The vertical dimension is `chassis.height`. List estimates and measurement sources in `provenance`.

### Contribute

1. Search [existing requests](https://github.com/JogBridge/community/issues) and link your model or revision.
2. Add one folder under `packs/` with a unique ID. Keep control IDs stable across revisions so existing profiles can still find their bindings.
3. Check the layout in **Pack editor → Guides**. Verify inputs in both directions and record how each output was checked.
4. Run `python tools/check_packs.py` with Python 3.10 or later. This checks the repository structure and asset references. Import in JogBridge to run the complete device and geometry checks.
5. Open a pull request with the model, evidence, testing method and any limitations.

Include only files you have permission to share. Preserve the license identifier in each manifest. See [pack notices](NOTICES.md) for the scope of the bundled definitions.
