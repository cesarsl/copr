# copr

Fedora COPR packaging monorepo.

## Packages

| Package | Description | Install |
| --- | --- | --- |
| [`heroic-games-launcher-bin`](packages/heroic-games-launcher-bin/) | Repackaging of official [Heroic Games Launcher](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher) release RPM (stable & beta) | `sudo dnf copr enable cesarsl/heroic-games-launcher && sudo dnf install heroic-games-launcher-bin` |

## Layout

```text
.
├── .copr/Makefile              # Shared SRPM build Makefile for COPR
├── .github/workflows/          # Automated version checks & webhook triggers
└── packages/
    └── <package-name>/         # Spec files and patches per package
```

## Updating

GitHub Actions workflows check upstream releases daily, bump the corresponding `.spec` files, and trigger COPR webhook builds when configured via repository secrets.
