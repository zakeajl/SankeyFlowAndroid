from pathlib import Path

ROOT = Path("SankeyFlowAndroid")
MAIN = ROOT / "app/src/main/java/com/antonio/sankeyflow/MainActivity.kt"
TRANSLATIONS = ROOT / "app/src/main/java/com/antonio/sankeyflow/ui/AppTranslations.kt"
TESTS = ROOT / "app/src/test/java/com/antonio/sankeyflow/ui/AppTranslationsTest.kt"
GRADLE = ROOT / "app/build.gradle.kts"

main = MAIN.read_text(encoding="utf-8")
start = "@Composable\nprivate fun AppSettingsDialog("
end = "\n@Composable\nprivate fun SettingsDialog("
if start not in main or end not in main:
    raise SystemExit("Could not locate the general settings dialog boundaries")
left = main.index(start)
right = main.index(end, left)
new_dialog = '''@Composable
private fun AppSettingsDialog(
    language: String,
    theme: String,
    onLanguageChange: (String) -> Unit,
    onThemeChange: (String) -> Unit,
    onAdvanced: () -> Unit,
    onManagePalettes: () -> Unit,
    onDismiss: () -> Unit
) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("Ajustes generales") },
        text = {
            Column(
                modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                OutlinedButton(onClick = onManagePalettes, modifier = Modifier.fillMaxWidth()) {
                    Text("Crear paletas")
                }
                Button(onClick = onAdvanced, modifier = Modifier.fillMaxWidth()) {
                    Text("Opciones avanzadas")
                }
                Divider()
                PreferenceDropdown(
                    title = "Idioma de la aplicación",
                    value = language,
                    options = listOf(
                        "system" to "Idioma del dispositivo",
                        "es" to "Español",
                        "en" to "English",
                        "fr" to "Français",
                        "de" to "Deutsch",
                        "pt" to "Português"
                    ),
                    onChange = onLanguageChange
                )
                PreferenceDropdown(
                    title = "Tema de la aplicación",
                    value = theme,
                    options = listOf(
                        "system" to "Según el dispositivo",
                        "light" to "Claro",
                        "dark" to "Oscuro"
                    ),
                    onChange = onThemeChange
                )
            }
        },
        confirmButton = { TextButton(onClick = onDismiss) { Text("Cerrar") } }
    )
}

@Composable
private fun PreferenceDropdown(
    title: String,
    value: String,
    options: List<Pair<String, String>>,
    onChange: (String) -> Unit
) {
    var expanded by remember { mutableStateOf(false) }
    val selectedLabel = options.firstOrNull { it.first == value }?.second ?: value

    Column(verticalArrangement = Arrangement.spacedBy(3.dp)) {
        Text(title, fontWeight = FontWeight.SemiBold)
        Box(modifier = Modifier.fillMaxWidth()) {
            OutlinedButton(
                onClick = { expanded = true },
                modifier = Modifier.fillMaxWidth()
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(selectedLabel, modifier = Modifier.weight(1f))
                    Text("▾", color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            DropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
                options.forEach { (code, label) ->
                    DropdownMenuItem(
                        text = { Text(label) },
                        onClick = {
                            onChange(code)
                            expanded = false
                        }
                    )
                }
            }
        }
    }
}
'''
main = main[:left] + new_dialog + main[right:]
MAIN.write_text(main, encoding="utf-8")

translations = TRANSLATIONS.read_text(encoding="utf-8")
translation_anchors = {
    '"Idioma de la aplicación" to "App language",': '"Idioma de la aplicación" to "App language", "Crear paletas" to "Create palettes", "Opciones avanzadas" to "Advanced options",',
    '"Idioma de la aplicación" to "Langue de l’application",': '"Idioma de la aplicación" to "Langue de l’application", "Crear paletas" to "Créer des palettes", "Opciones avanzadas" to "Options avancées",',
    '"Idioma de la aplicación" to "App-Sprache",': '"Idioma de la aplicación" to "App-Sprache", "Crear paletas" to "Paletten erstellen", "Opciones avanzadas" to "Erweiterte Optionen",',
    '"Idioma de la aplicación" to "Idioma da aplicação",': '"Idioma de la aplicación" to "Idioma da aplicação", "Crear paletas" to "Criar paletas", "Opciones avanzadas" to "Opções avançadas",',
}
for old, new in translation_anchors.items():
    if old not in translations:
        raise SystemExit(f"Translation anchor missing: {old}")
    translations = translations.replace(old, new, 1)
TRANSLATIONS.write_text(translations, encoding="utf-8")

tests = TESTS.read_text(encoding="utf-8")
test_anchor = '''    @Test
    fun translatesThemeSelectorLabels() {'''
new_test = '''    @Test
    fun translatesSettingsShortcutsIntoAllSupportedLanguages() {
        assertEquals("Create palettes", translateAppText("Crear paletas", "en"))
        assertEquals("Options avancées", translateAppText("Opciones avanzadas", "fr"))
        assertEquals("Erweiterte Optionen", translateAppText("Opciones avanzadas", "de"))
        assertEquals("Criar paletas", translateAppText("Crear paletas", "pt"))
    }

    @Test
    fun translatesThemeSelectorLabels() {'''
if test_anchor not in tests:
    raise SystemExit("Translation-test insertion point not found")
TESTS.write_text(tests.replace(test_anchor, new_test, 1), encoding="utf-8")

gradle = GRADLE.read_text(encoding="utf-8")
if "versionCode = 6" not in gradle:
    raise SystemExit("Expected the current Play candidate versionCode 6")
GRADLE.write_text(gradle.replace("versionCode = 6", "versionCode = 7", 1), encoding="utf-8")

for relative in [
    "BUILD_STATUS.md",
    "README.md",
    "docs/PLAY_STORE_LISTING_ES.md",
    "docs/PLAY_STORE_RELEASE_CHECKLIST.md",
]:
    path = ROOT / relative
    content = path.read_text(encoding="utf-8")
    content = content.replace("versionCode 6", "versionCode 7")
    content = content.replace("versionCode 6)", "versionCode 7)")
    path.write_text(content, encoding="utf-8")

print("Settings panel simplified; translations and tests updated; versionCode set to 7.")
