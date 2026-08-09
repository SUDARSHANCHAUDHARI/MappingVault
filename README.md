<h1 align="center">MappingVault</h1>

<p align="center">Archives R8/ProGuard mapping.txt per app+version so Play crash stack traces stay de-obfuscatable long after the…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Archives R8/ProGuard mapping.txt per app+version so Play crash stack traces stay de-obfuscatable long after the build dir is gone. Stdlib only. Vault: ~/Documents/MappingVault/<app>/<version>/mapping.txt

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="MappingVault screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/MappingVault.git
cd MappingVault
```

## Usage

```bash
python3 mapping_vault.py archive <mapping.txt> --app AppName --version 1.4.0 [--code 42]
python3 mapping_vault.py list [--app AppName]
python3 mapping_vault.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**MappingVault** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
