# Urban Life 3D — Android APK

This is the native Android application project. It packages the current 3D game in an Android Activity using WebViewAssetLoader, with a landscape, immersive full-screen presentation and Android app identity. It is an installable APK, not a browser shortcut or PWA wrapper.

## Build

A GitHub Actions workflow builds a debug APK whenever files under `android/` change on the `urban-life-3d` branch, and can also be started manually.

1. Open the repository Actions tab.
2. Select **Build Urban Life 3D APK**.
3. Download the `urban-life-3d-debug-apk` artifact from a successful run.
4. Extract `app-debug.apk` and install it on an Android device.

## Technical notes

- Kotlin Android host, package `com.urbanlife3d`.
- Minimum Android API 23; compile/target API 35.
- Landscape and immersive full-screen mode.
- Game files are bundled under `app/src/main/assets`.
- Three.js currently loads from jsDelivr, so the first game launch and 3D runtime require an internet connection. Offline bundling of Three.js is the next packaging hardening step.
- This is a debug-signed APK for testing, not yet a Play Store release build. A release keystore must be configured securely before distribution.
- The existing PWA remains separate. No other repository or branch is modified.
