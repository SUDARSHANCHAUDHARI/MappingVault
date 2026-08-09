# MappingVault

Archives R8/ProGuard `mapping.txt` per app+version so Play crash stack traces stay
de-obfuscatable after the build dir is gone. Stdlib only.

```bash
python3 mapping_vault.py archive <mapping.txt> --app AppName --version 1.4.0 [--code 42]
python3 mapping_vault.py list [--app AppName]
```
Vault: ~/Documents/MappingVault/<app>/<version>/mapping.txt
