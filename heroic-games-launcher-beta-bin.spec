%global debug_package %{nil}
%global __brp_check_rpaths %{nil}
%global __brp_strip %{nil}
%global __brp_strip_comment_note %{nil}
%global __brp_strip_static_archive %{nil}

%global upstream_version 3.0.0-beta.3

Name:           heroic-games-launcher-beta-bin
Version:        3.0.0~beta.3
Release:        1%{?dist}
Summary:        Open source GOG, Epic Games, and Amazon Games launcher for Linux (beta)

License:        GPL-3.0-only
URL:            https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher
ExclusiveArch:  x86_64 aarch64

Source0:        %{url}/releases/download/v%{upstream_version}/Heroic-%{upstream_version}-linux-x86_64.rpm
Source1:        %{url}/releases/download/v%{upstream_version}/Heroic-%{upstream_version}-linux-aarch64.rpm

AutoReqProv:    no
Provides:       heroic-games-launcher = %{version}-%{release}
Conflicts:      heroic-games-launcher
Conflicts:      heroic-games-launcher-bin

Requires:       alsa-lib
Requires:       at-spi2-atk
Requires:       cairo
Requires:       cups-libs
Requires:       dbus-libs
Requires:       expat
Requires:       glib2
Requires:       gtk3
Requires:       libdrm
Requires:       libgbm
Requires:       libX11
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libXrandr
Requires:       libxcb
Requires:       libxkbcommon
Requires:       mesa-libGL
Requires:       nspr
Requires:       nss
Requires:       pango

%description
Heroic is an open source game launcher for Linux that supports Epic Games Store
(via Legendary), GOG (via gogdl), and Amazon Games (via Nile).

This package repackages the official upstream beta (pre-release) RPM.

%prep
rm -rf %{name}-%{version}
mkdir -p %{name}-%{version}
cd %{name}-%{version}
%ifarch x86_64
rpm2cpio %{SOURCE0} | cpio -idmv
%endif
%ifarch aarch64
rpm2cpio %{SOURCE1} | cpio -idmv
%endif

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}
cp -a %{name}-%{version}/* %{buildroot}/
mkdir -p %{buildroot}%{_bindir}
if [ -d %{buildroot}/opt/Heroic ] && [ ! -e %{buildroot}%{_bindir}/heroic ]; then
    ln -sf /opt/Heroic/heroic %{buildroot}%{_bindir}/heroic
fi

%files
/opt/Heroic
%{_bindir}/heroic
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/*/apps/*
%exclude /usr/lib/.build-id

%changelog
* Mon Dec 21 2026 cesarsl <cesarsl@users.noreply.github.com> - 3.0.0~beta.3-1
- Initial beta package for v3.0.0-beta.3
