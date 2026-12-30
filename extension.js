import Gio from 'gi://Gio'
import GLib from 'gi://GLib'
import St from 'gi://St'
import { Extension } from 'resource:///org/gnome/shell/extensions/extension.js'
import * as Main from 'resource:///org/gnome/shell/ui/main.js'

export default class PowerColorExtension extends Extension {
  constructor(metadata) {
    super(metadata)
    this._proxy = null
    this._proxySignalId = null
    this._settingsSignalId = null
    this._timeoutId = null
    this._icon = null
    this._iconSignalIds = []
    this._powerIcon = null
    this._powerIconContainer = null
    this._powerIconVisibleId = null
    this._powerIconHidden = false
  }

  enable() {
    this._settings = this.getSettings()
    this._proxy = null
    this._proxySignalId = null
    this._settingsSignalId = null
    this._timeoutId = null
    this._clearIcon()
    this._restorePowerIcon()

    this._syncPowerIndicator()

    this._timeoutId = GLib.timeout_add(GLib.PRIORITY_DEFAULT, 1500, () => {
      this._timeoutId = null
      this._init()
      return GLib.SOURCE_REMOVE
    })
  }

  _init() {
    try {
      const proxy = new Gio.DBusProxy({
        g_bus_type: Gio.BusType.SYSTEM,
        g_name: 'net.hadess.PowerProfiles',
        g_object_path: '/net/hadess/PowerProfiles',
        g_interface_name: 'net.hadess.PowerProfiles',
      })

      this._proxy = proxy
      proxy.init_async(GLib.PRIORITY_DEFAULT, null, (source, result) => {
        if (this._proxy !== proxy) return
        try {
          proxy.init_finish(result)
          this._proxySignalId = proxy.connect(
            'g-properties-changed',
            () => this._sync(),
          )
          this._settingsSignalId = this._settings.connect('changed', () => {
            this._sync()
            this._syncPowerIndicator()
          })
          this._sync()
          this._syncPowerIndicator()
        } catch (e) {
          console.error(`[PowerColor] Init finish error: ${e.message}`)
        }
      })
    } catch (e) {
      console.error(`[PowerColor] Init Error: ${e.message}`)
    }
  }

  _isBatteryIcon(actor) {
    if (!(actor instanceof St.Icon)) return false

    // GNOME 45+ sets `gicon` (Gio.ThemedIcon) in addition to `icon_name`.
    const iconNames = [
      ...(actor.gicon?.get_names?.() ?? []),
      actor.icon_name,
      actor.fallback_icon_name,
    ].filter(Boolean)

    return iconNames.some((name) => name.includes('battery'))
  }

  _findBatteryIcon(actor) {
    if (!actor) return null
    if (this._isBatteryIcon(actor)) return actor

    for (const child of actor.get_children?.() ?? []) {
      const found = this._findBatteryIcon(child)
      if (found) return found
    }
    return null
  }

  _getBatteryIcon() {
    const quickSettings = Main.panel.statusArea.quickSettings
    if (!quickSettings?._indicators) return null

    // GNOME 45+: the power status indicator owns the battery icon.
    const system = quickSettings._system
    if (system?._indicator && this._isBatteryIcon(system._indicator)) {
      return system._indicator
    }

    return this._findBatteryIcon(quickSettings._indicators)
  }

  _clearIcon() {
    if (!this._icon) return
    for (const id of this._iconSignalIds) {
      this._icon.disconnect(id)
    }
    this._iconSignalIds = []
    this._icon.set_style(null)
    this._icon = null
  }

  _sync() {
    if (!this._proxy || !this._settings) return

    const icon = this._getBatteryIcon()
    if (icon !== this._icon) {
      this._clearIcon()
      if (icon) {
        this._icon = icon
        this._iconSignalIds = [
          icon.connect('notify::gicon', () => this._sync()),
          icon.connect('notify::icon-name', () => this._sync()),
        ]
      }
    }
    if (!icon) return

    const profile =
      this._proxy.get_cached_property('ActiveProfile')?.unpack() || 'balanced'

    const modes = {
      'power-saver': ['saver-enabled', 'saver-color'],
      performance: ['performance-enabled', 'performance-color'],
      balanced: ['balanced-enabled', 'balanced-color'],
    }
    const mode = modes[profile]
    const color =
      mode && this._settings.get_boolean(mode[0])
        ? this._settings.get_string(mode[1])
        : null

    // Inline style on the St.Icon overrides theme rules such as Yaru's
    // `#panel .system-status-icon { color: ... !important; }`.
    icon.set_style(color ? `color: ${color};` : null)
  }

  _isPowerProfileIcon(actor) {
    if (!(actor instanceof St.Icon)) return false

    const iconNames = [
      ...(actor.gicon?.get_names?.() ?? []),
      actor.icon_name,
      actor.fallback_icon_name,
    ].filter(Boolean)

    return iconNames.some(
      (name) =>
        name.includes('power-profile-') || name.includes('gnome-power-manager'),
    )
  }

  _getPowerProfilesIndicator() {
    const quickSettings = Main.panel.statusArea.quickSettings
    if (!quickSettings?._indicators) return null

    // GNOME Shell's built-in Power Mode indicator in the top bar.
    if (quickSettings._powerProfiles?._indicator) {
      return quickSettings._powerProfiles
    }

    // Fallback if the internal property name changes in a future version.
    const findPowerIcon = (actor) => {
      if (!actor) return null
      if (this._isPowerProfileIcon(actor)) return actor
      for (const child of actor.get_children?.() ?? []) {
        const found = findPowerIcon(child)
        if (found) return found
      }
      return null
    }

    for (const child of quickSettings._indicators.get_children()) {
      const icon =
        child?._indicator && this._isPowerProfileIcon(child._indicator)
          ? child._indicator
          : findPowerIcon(child)
      if (icon) return { _indicator: icon }
    }
    return null
  }

  _restorePowerIcon() {
    if (!this._powerIcon) return

    if (this._powerIconVisibleId) {
      this._powerIcon.disconnect(this._powerIconVisibleId)
      this._powerIconVisibleId = null
    }

    const toggle = this._powerIconContainer?._powerProfilesToggle
    if (toggle) {
      // Match GNOME's own behavior: visible only when not in balanced mode.
      this._powerIcon.visible = toggle.checked
    } else if (this._powerIconHidden) {
      this._powerIcon.visible = true
    }

    this._powerIcon = null
    this._powerIconContainer = null
    this._powerIconHidden = false
  }

  _syncPowerIndicator() {
    if (!this._settings) return

    const hide = this._settings.get_boolean('hide-power-mode-indicator')
    const container = this._getPowerProfilesIndicator()
    const icon = container?._indicator ?? null

    if (icon !== this._powerIcon) {
      this._restorePowerIcon()
      if (icon) {
        this._powerIcon = icon
        this._powerIconContainer = container
        // GNOME re-shows the icon via a property binding whenever the power
        // profile becomes non-balanced, so re-hide it when that happens.
        this._powerIconVisibleId = icon.connect('notify::visible', () => {
          if (
            this._settings?.get_boolean('hide-power-mode-indicator') &&
            icon.visible
          ) {
            this._powerIconHidden = true
            icon.visible = false
          }
        })
      }
    }

    if (!icon) return

    if (hide) {
      if (icon.visible) {
        this._powerIconHidden = true
        icon.visible = false
      }
    } else {
      const toggle = container._powerProfilesToggle
      if (toggle) {
        const shouldShow = toggle.checked
        if (icon.visible !== shouldShow) icon.visible = shouldShow
      } else if (this._powerIconHidden) {
        icon.visible = true
      }
      this._powerIconHidden = false
    }
  }

  disable() {
    if (this._timeoutId) {
      GLib.source_remove(this._timeoutId)
      this._timeoutId = null
    }

    if (this._proxy && this._proxySignalId) {
      this._proxy.disconnect(this._proxySignalId)
      this._proxySignalId = null
    }
    if (this._settings && this._settingsSignalId) {
      this._settings.disconnect(this._settingsSignalId)
      this._settingsSignalId = null
    }

    this._clearIcon()
    this._restorePowerIcon()

    this._proxy = null
    this._settings = null
  }
}
