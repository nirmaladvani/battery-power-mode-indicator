# Battery Power Mode Indicator

[<img src="https://github.com/aunetx/files_utils/raw/master/get_it_on_gnome_extensions.png" height="100" align="right">](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)

<p>
<!-- DOWNLOADS-BADGE-START -->
<a href="https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/"><img src="https://img.shields.io/badge/Downloads-2185-blue" alt="Downloads"></a>
<!-- DOWNLOADS-BADGE-END -->
<a href="https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json"><img src="https://img.shields.io/badge/GNOME-45--51-77767B?logo=gnome&logoColor=white" alt="GNOME Version"></a>
<a href="https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json"><img src="https://img.shields.io/badge/Version-7-blue" alt="Version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--2.0-blue" alt="License"></a>
<a href=""><img src="https://img.shields.io/github/stars/nirmaladvani/battery-power-mode-indicator?style=flat&color=yellow&label=Stars" alt="Stars"></a>
</p>

A GNOME Shell extension that visually indicates your active power profile by changing the battery icon color.

## Features

- **Real-time Updates**: Instant color changes when switching power profiles
- **Full Customization**: Adjustable colors via extension preferences
- **Hide Power Mode Indicator icon**: Hide Power Mode Indicator icon in Gnome 50+ via extension preferences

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

**Wayland:** Restart or logout and login back.

**X11:** Restart GNOME Shell: Alt+F2, type R, and press Enter

## Downloads

[![Downloads over time](assets/downloads-graph.svg)](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)
