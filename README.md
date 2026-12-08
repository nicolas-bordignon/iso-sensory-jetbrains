# ISO-SENSORY Theme — JetBrains / Android Studio & Firefox Color

A visual accessibility dark theme built on a strict **12-color fixed-luminance (OKLCH) palette**, designed to minimize eye strain, glare, and cognitive visual noise during long coding sessions.

This repository provides a **programmatic generator** (`gerar.py`) that builds both the **JetBrains / Android Studio UI + Editor Color Scheme plugin** and a **Firefox Color theme URL encoder** (`firefox-color.py`) from a single source of truth.

---

## Palette Specification (12 Colors Only)

Every UI surface, border, syntax token, diff stripe, and icon color is strictly constrained to this 12-color palette (zero ad-hoc hues, flat `arc: 0` geometry):

| Token | Hex | Role |
| :--- | :--- | :--- |
| `bg` | `#21242B` | Primary canvas & editor background |
| `surface` | `#282C34` | Elevated panels, tabs, popups, diff background |
| `overlay` | `#393D45` | Borders, separators, hover/inactive selection |
| `fg` | `#C1C6D0` | Primary text & identifiers |
| `comment` | `#7F848E` | Secondary text, comments, line numbers |
| `blue` | `#6699CC` | Functions, focus rings, modified VCS status |
| `green` | `#66B285` | Strings, added VCS status, passed checks |
| `red` | `#D9737F` | Errors, XML/HTML tags, breakpoints |
| `yellow` | `#CDA861` | Annotations, warnings, search highlights |
| `magenta` | `#B48EAD` | Keywords, merged VCS status |
| `cyan` | `#56B6C2` | Classes, interfaces, types, links |
| `orange` | `#D19A66` | Numbers, constants, enum entries, attributes |

---

## Repository Structure

```text
.
├── gerar.py                          # Generates UI theme JSON, editor XML/ICLS, and plugin.xml
├── firefox-color.py                  # Encodes the palette into a Firefox Color shareable URL
├── ISO-SENSORY.icls                  # Standalone JetBrains editor color scheme
└── src/
    ├── META-INF/plugin.xml           # JetBrains plugin descriptor (2024.1+ / build 241+)
    └── themes/
        ├── iso-sensory.theme.json    # Complete JetBrains UI theme + icon palette
        └── ISO-SENSORY.xml           # Bundled editor color scheme (Kotlin, Java, XML, JSON, Diff, Console)
```

---

## Usage

### 1. Install in JetBrains IDEs / Android Studio

**Option A — Full UI + Editor Theme Plugin (`.jar`)**
```bash
# Package the plugin from src/
cd src && zip -r ../iso-sensory-theme.jar META-INF themes && cd ..
```
Then in your IDE: **Settings → Plugins → ⚙️ → Install Plugin from Disk…** → select `iso-sensory-theme.jar` and activate **ISO-SENSORY** under **Appearance & Behavior → Appearance → Theme**.

**Option B — Editor Color Scheme Only (`.icls`)**
In your IDE: **Settings → Editor → Color Scheme → ⚙️ → Import Scheme…** → select `ISO-SENSORY.icls`.

### 2. Regenerate Theme Artifacts
```bash
python3 gerar.py
```

### 3. Generate Firefox Color Theme URL
`firefox-color.py` reproduces Firefox Color's `json-url` (`lzma` codec) pipeline — `msgpack` → raw LZMA (`FORMAT_ALONE` with patched 8-byte uncompressed length header for `LZMA-JS` compatibility) → URL-safe Base64 — and validates round-trip decoding via `assert`.

```bash
pip install msgpack
python3 firefox-color.py
```
Open the printed `https://color.firefox.com/?theme=...` URL in Firefox with the **Firefox Color** extension installed.
