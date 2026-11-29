# Sync progress parity

Smartschool now uses the existing Liquid Glass progress panel's content and motion: 28px padding, a 144×124 visual stage, 110px orbit ring with three dots, a tilted 72px backplate and 72px main tile, 30px sync glyph, 22px scaled heading, and the same indeterminate track. Enter remains 200/240ms and exit 140ms; orbit rotation remains 2400ms, glyph rotation 1800ms and track sweep 1600ms. Only the glass material and theme palette differ: Smartschool's panel and main tile are opaque, with the same corner geometry.

Native tests/qml_sync_progress_parity.py passed with eight captures at 100%/1100×800 and 135%/760×600 in both modes and light/dark. The harness compares identical panel/stage/ring/backplate/tile/glyph geometry between modes, validates exact animation durations, and compares two rendered visual-stage frames to confirm real visible motion. It checks that active/render-hidden/reduced-motion gates stop loops, Escape cannot dismiss work, prior focus returns on close, setup waiting hides activity-only effects, and a 360×420 view with 200% text remains keyboard-scrollable. All captures completed with zero QML warnings; priority originals were visually inspected. manifest.json records dimensions.

The fixture is an isolated QtQuick scene: no backend, account data, credentials, real sync, network operation or percentage-completion simulation. Header spinner integration belongs to the parent Main.qml change and is not claimed by this isolated test. Capsule.qml was not changed for this task.

Skipped real syncing and packaged executable rebuilding. Actual service completion/failure behavior is unchanged and was not re-exercised by this visual fixture.
