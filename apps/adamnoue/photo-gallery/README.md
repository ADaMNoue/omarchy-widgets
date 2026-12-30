# Photo Gallery

A photo gallery app for Omalauncher. It synchronizes photos from the phone folders granted to the
launcher (`DCIM` and `Pictures`), keeps favorites and albums with cover selection and crop alignment,
persists photo rotation, and has a fullscreen viewer with swipe navigation and pinch-to-zoom.

The helper scripts (sync, thumbnails, contact-sheet atlases, duplicate detection and safe file
deletion) are embedded in `app.owl` and written to `~/.cache/photo-gallery/` on first run, since the
store publishes an app as one file. The app asks for the launcher's phone-folder permission
(Settings › permissions › phone folders) when `DCIM` or `Pictures` is not available yet.

The interface text is localized in `strings`: English is the default set, with Russian included.
