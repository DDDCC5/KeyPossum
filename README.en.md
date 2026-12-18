[**Download 0.1.2-alpha.1**](https://github.com/DDDCC5/KeyPossum/releases/tag/v0.1.2-alpha.1) — macOS DMG and Windows portable ZIP. This preview improves key verification, countdown cancellation and device checks.

<p align="center"><img src="assets/keypossum.png" width="140" alt="An opossum playing dead on a keycap"></p>

# KeyPossum

**Play dead. Clean happy.** A native, offline keyboard-cleaning utility for macOS and Windows.

[简体中文](README.md)

**Run the 15-second trial on first use and after updating.** Check typing, media keys, mouse actions, trackpad movement, taps, scrolling and gestures. Confirm only if every applicable input is blocked. Windows touchscreen devices are unsupported. See [verification status](docs/verification.md).

## Flow

Choose a random or custom four-character combination. The characters must be distinct ASCII letters/digits, excluding O, 0, I and 1; custom combinations can be saved locally. Press the four physical keys together for recognition, release all keys, then wait through a 3-second countdown. During verification the keyboard is paused and the mouse can cancel. Verification and preparation time out after 60 seconds in total. Any input during preparation cancels the countdown. Switching away from KeyPossum ends the session.

The small topmost window keeps your four keys and remaining time visible. Hold **only those four keys for 5 continuous seconds** to unlock. Releasing a key or pressing an extra key/modifier resets progress. Input automatically returns at **180 seconds**. The first capability trial lasts only 15 seconds. The app stays open after cleaning.

Uses English keycap positions, independent of IME text. Other keyboard layouts need physical chord qualification. This gesture prevents accidental activation; it is not a secret or security password.

## Platforms

- macOS 26+, Apple Silicon; Swift, AppKit/SwiftUI, CoreGraphics.
- Windows 11 x64, Intel/AMD, non-touchscreen; C#, .NET 10, WPF, Win32.
- System language selects Chinese or English (English fallback).

Internal and external devices are included in qualification. Device changes end the session. Power/firmware controls, Windows secure attention and protected system pathways are exceptions. Native hooks do not imply complete driver/gesture coverage.

## Build

macOS with Xcode 26+ or equivalent Command Line Tools:

```sh
bash scripts/build-macos.sh
```

Windows with .NET 10 SDK:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build-windows.ps1
```

Build outputs go to `dist/`. The Windows distribution bundles the .NET runtime. Keep its files together. GitHub Actions builds and uploads artifacts without publishing releases automatically.

## Privacy and recovery

No accounts, telemetry, network requests or keystroke logs. Only local preferences and capability confirmation are stored. Separate UI heartbeat, native timers and a supervisor restore input if the app becomes unresponsive. No drivers are installed or hardware devices disabled. This is a cleaning aid, not a security lock.

Alpha builds are unsigned (macOS uses ad-hoc signing) and are not notarized. Use the OS's per-app approval UI if you trust the source; do not disable system-wide security controls.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [test checklist](docs/testing.md), and [MIT license](LICENSE). Artwork provenance and prompt are in [assets/README.md](assets/README.md).
