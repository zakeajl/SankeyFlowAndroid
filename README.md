# Sankey Flow Android

Native Kotlin + Jetpack Compose editor for Sankey diagrams. Flow parsing, graph layout, rendering, project storage and palette management run locally on the device.

## First Google Play release preparation — 1.0.0

- Keeps application ID `com.antonio.sankeyflow.v3` so it remains the same Android app.
- Version code 6, version name 1.0.0.
- Compile SDK and target SDK 36 (Android 16), minimum Android 8 (API 26).
- Adds persisted appearance modes: follow Android system, always light, always dark.
- App-wide dark palette, matching dialogs and system status/navigation icon contrast.
- Retains language support: automatic, Spanish, English, French, German and Portuguese.
- 14 built-in palettes and personal palettes with HEX/color-picker editing, local storage and JSON import/export.
- No ads, analytics SDK, account system, developer-side synchronization or Internet permission.

## Build and verification

GitHub Actions runs JVM tests, assembles a device-test APK and builds the release Android App Bundle (AAB). The AAB is signed only if the publisher configures their own upload keystore as GitHub Actions secrets. Without that key it is an unsigned validation artifact, not ready to upload to Play Console.

See `SankeyFlowAndroid/docs/PLAY_STORE_RELEASE_CHECKLIST.md`, `PLAY_STORE_LISTING_ES.md` and `PRIVACY_POLICY_ES_DRAFT.md`. The developer name/contact placeholders and public HTTPS privacy-policy URL must be completed before submitting the app for review.

<!-- CI trigger -->
