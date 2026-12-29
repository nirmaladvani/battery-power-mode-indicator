# Battery Power Mode Indicator

<!-- downloads-badge:start -->
[![Downloads](https://img.shields.io/badge/downloads-1976-blue)](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)
<!-- downloads-badge:end -->
[![Stars](https://img.shields.io/github/stars/nirmaladvani/battery-power-mode-indicator?style=flat&color=yellow)](https://github.com/nirmaladvani/battery-power-mode-indicator/stargazers)
[![License](https://img.shields.io/badge/license-GPL--2.0-blue)](https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/LICENSE)
[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnirmaladvani%2Fbattery-power-mode-indicator%2Fmain%2Fmetadata.json&query=%24.version&label=version)](https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json)
[![GNOME Version](https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnirmaladvani%2Fbattery-power-mode-indicator%2Fmain%2Fmetadata.json&search=%22shell-version%22%3A%5Cs%2A%5C%5B%5Cs%2A%22%28%5Cd%2B%29%22%5B%5E%5C%5D%5D%2A%22%28%5Cd%2B%29%22%5Cs%2A%5C%5D&replace=%241-%242&label=GNOME&color=77767B&logo=gnome&logoColor=white)](https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json)


[<img src="https://github.com/aunetx/files_utils/raw/master/get_it_on_gnome_extensions.png" height="100" align="right">](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)

---


A GNOME Shell extension that visually indicates your active power profile by changing the battery icon color.

## Features

- **Real-time Updates**: Instant color changes when switching power profiles
- **Full Customization**: Adjustable colors via extension preferences
- **Broad Compatibility**: Works with GNOME Shell 45–51

## Installation

### EGO website (Recommended)
1. Install the [GNOME Shell Integration browser extension](https://wiki.gnome.org/Projects/GnomeShellIntegration)
2. Visit [extensions.gnome.org/extension/9204/battery-power-mode-indicator/](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)
3. Click the toggle to install and enable

### Manual Installation
```
git clone https://github.com/nirmaladvani/battery-power-mode-indicator.git 
```

```
cd battery-power-mode-indicator
mkdir -p ~/.local/share/gnome-shell/extensions/battery-power-mode-indicator@nirmaladvani.github.com
```
```
cp -r ./* ~/.local/share/gnome-shell/extensions/battery-power-mode-indicator@nirmaladvani.github.com/
```

```
glib-compile-schemas ~/.local/share/gnome-shell/extensions/battery-power-mode-indicator@nirmaladvani.github.com/schemas/
```

**X11:** Restart GNOME Shell: Alt+F2, type R, and press Enter

**Wayland:** Restart or logout and login back.

## Downloads

[![Downloads over time](assets/downloads-graph.svg)](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)
