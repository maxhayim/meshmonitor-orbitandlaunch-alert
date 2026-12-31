# Changelog

All notable changes to Orbit and Launch Alert are documented here.
This project uses [Semantic Versioning](https://semver.org/) with its own version sequence.

## [v1.1.0] — 2026-12-31

### Added
- `--instance=NAME` script argument. Each instance keeps its own data folder (`OLA_CACHE_DIR` with `_NAME` appended), so two Timer Triggers running the script, for example one on Meshtastic and one on MeshCore, never share a record of what was sent and both get every alert. Without the argument nothing changes. A name that is not 1-32 letters, digits, `-` or `_` is reported, not replaced.
- README **Mesh etiquette** section: what the script sends, how long its messages are, which channel to use (never the default public channel), the timer interval it is meant for, and the cooldown to set, following MeshMonitor's [Bot, Script and Add-on Etiquette](https://meshmonitor.org/features/bot-etiquette).

## [v1.0.1] — 2026-11-30

First run against the live providers. Fixes two problems the offline fixtures could not show.

### Fixed
- An unknown NORAD ID (`!ola sat 99999999`) put all CelesTrak requests into backoff, so `!ola visible` and `!ola satellites` failed until it expired. CelesTrak now answers an unknown catalog number with HTTP 404; this is treated as "not found" and no longer counts as a provider failure.
- Docked spacecraft and station modules (Poisk, Soyuz, Progress, Nauka, Tianzhou, Shenzhou…) in the `stations` group were listed as separate passes, and on a Timer Trigger each one could send its own alert. Passes of objects flying together are now merged into one, preferring the ISS or Tiangong.
- Satellite error replies now give the real reason (`HTTP 503`, `backing off`, `rate limited`) instead of always saying "offline, no cache".
- The dedupe ledger was pruned with the wall clock instead of the run's clock. No effect in normal use, but a test began failing once the date moved past its fixture.

### Verified
- Live Launch Library 2 (`2.3.0`) and CelesTrak GP requests: every `!ola` command, Timer Trigger output and dedupe, the `starlink` group (≈2 s).

## [v1.0.0] — 2026-11-04

Initial release: rocket launches and satellite tracking for MeshMonitor.

### Added
- `orbit_and_launch_alert.py`, a single-file MeshMonitor script (Python 3.8+) with `mm_meta` (name, emoji, version, author, source).
- Rocket launches from The Space Devs Launch Library 2 (`2.3.0`): countdown alerts (default T-24H, T-1H, T-15M, scheduled T-0), delay / reschedule / hold / cancellation / removed-from-schedule alerts, and outcomes (success, failure, partial failure, in flight) only when the source reports them.
- Launch filters: country, agency, launch site (with `cape`, `vandenberg`, `starbase` presets), rocket, and mission. Optional distance to the pad.
- Satellite passes from CelesTrak GP (OMM JSON) propagated locally with `sgp4`: AOS, max elevation and time, LOS, duration, azimuths. Groups and NORAD IDs supported.
- ISS visible-pass estimates (dark sky, sunlit satellite, elevation), labeled as estimates.
- Commands: `!ola`, `!ola launch`, `!ola launches`, `!ola iss`, `!ola satellites`, `!ola sat <NORAD>`, `!ola visible`, `!ola status`, `!ola demo`, `!ola help` (plus `/ola`).
- MeshMonitor Auto Responder mode (`MESSAGE`) and Timer Trigger mode (`TIMER_NAME`) with JSON-only stdout.
- Standalone polling mode with `--once`.
- Persistent notification ledger, atomic bounded cache, freshness labels (`CACHED 3H`), offline operation from valid cache.
- Rate-limit handling: HTTP 429 / throttle detection, `Retry-After`, exponential backoff, CelesTrak 403 handling.
- Optional MQTT publishing via `mosquitto_pub`, off by default, off inside MeshMonitor unless allowed, never republishes MQTT-bridged commands.
- Offline demo mode with clearly labeled simulated alerts.
- Offline test suite with synthetic fixtures; GitHub Actions on Python 3.8 and 3.12.
- Documentation: README, configuration, providers, MeshMonitor setup, examples.
