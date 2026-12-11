# Sankey Flow Android

Native Kotlin + Jetpack Compose editor for Sankey diagrams. Flow parsing, graph layout, rendering, project storage and palette management run locally on the device; no network connection is required by the app.

## Development build 0.3.0

### Diagram editor
- Live Sankey preview with zoom and scrolling.
- PNG, SVG and flow-text export; flow-text import.
- Saved projects retain flow text and the full visual settings.
- Advanced numeric controls provide a quick slider and direct numeric entry.
- Colour settings support a visual picker and direct HEX editing.

### Palettes
- 14 built-in palettes, including high-contrast and colour-blind-friendly options.
- Create, rename, edit and delete personal palettes.
- Each custom palette supports 2–16 colours, HEX editing and a visual colour picker.
- Custom palettes are stored locally and can be exported/imported as JSON.
- Existing built-in palette IDs (`a`–`d`) remain stable so projects from earlier versions keep their selected palette.

### Languages
- App-wide language selector in General settings.
- Automatic device language, Spanish, English, French, German and Portuguese.
- Language selection is stored on the device. Existing project names and flow labels are kept as entered.

### Android compatibility
- Application ID remains `com.antonio.sankeyflow.v3`, allowing this build to update the 0.2.2 installation without changing its local app data.
- Version code 5, version name 0.3.0.
- Compile SDK and target SDK 36 (Android 16).
- The build uses Android Gradle Plugin 8.9.1 and Gradle 8.11.1.

## Build and verification

GitHub Actions verifies the source archive, runs JVM unit tests and creates a debug APK plus an editable source ZIP. The APK is for device testing; Google Play publication will require a separately signed Android App Bundle and completion of the Play Console listing and declarations.

The launcher artwork bundled in the app is the SankeyMATIC logo from the upstream project: https://github.com/nowthis/sankeymatic
