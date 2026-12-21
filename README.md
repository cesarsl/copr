# heroic-games-launcher-bin

COPR packaging for [Heroic Games Launcher](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher), repackaging the official upstream release RPM.

## Install

```bash
sudo dnf copr enable cesarsl/heroic-games-launcher

# Stable
sudo dnf install heroic-games-launcher-bin

# Beta (pre-release)
sudo dnf install heroic-games-launcher-beta-bin
```

## Updating

A GitHub Actions workflow checks daily for new upstream releases, bumps `heroic-games-launcher-bin.spec`, and triggers a COPR webhook build (when `COPR_WEBHOOK_URL` is configured as a repository secret).
