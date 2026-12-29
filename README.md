# Battery Power Mode Indicator


<p>
<!-- DOWNLOADS-BADGE-START -->
<a href="https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/"><img src="https://img.shields.io/badge/Downloads-1978-blue" alt="Downloads"></a>
<!-- DOWNLOADS-BADGE-END -->
<a href="https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json"><img src="https://img.shields.io/badge/GNOME-45--51-77767B?logo=gnome&logoColor=white" alt="GNOME Version"></a>
<a href="https://github.com/nirmaladvani/battery-power-mode-indicator/blob/main/metadata.json"><img src="https://img.shields.io/badge/Version-6-blue" alt="Version"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--2.0-blue" alt="License"></a>
<a href="stargazers"><img src="https://img.shields.io/github/stars/nirmaladvani/battery-power-mode-indicator?style=flat&color=yellow&label=Stars" alt="Stars"></a>
</p>


[<img src="https://github.com/aunetx/files_utils/raw/master/get_it_on_gnome_extensions.png" height="100" align="right">](https://extensions.gnome.org/extension/9204/battery-power-mode-indicator/)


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
