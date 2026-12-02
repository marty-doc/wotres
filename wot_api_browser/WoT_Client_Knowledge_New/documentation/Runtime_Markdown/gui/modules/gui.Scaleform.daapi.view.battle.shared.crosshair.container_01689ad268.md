# gui.Scaleform.daapi.view.battle.shared.crosshair.container

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.crosshair.container
- **Objects:** 242
- **Updated:** 2026-12-02 11:00:45

## Objects

### gui.Scaleform.daapi.view.battle.shared.crosshair.container

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/container.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AUTOLOADERBOOSTVIEWSOUNDS", 
    "AutoloaderBoostSoundEvents", 
    "BATTLE_VIEW_ALIASES", 
    "BattleReplay", 
    "BattleSharedLayoutType", 
    "CROSSHAIR_VIEW_ID", 
    "CallbackDelayer", 
    "CrosshairPanelContainer", 
    "CrosshairPanelContainerMeta", 
    "DEPTH_OF_Aim", 
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "FADE_TIMEOUT", 
    "GUI", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "INGAME_GUI", 
    "InputKeyMode", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PluginsCollection", 
    "RoleHelpPlugin", 
    "WWISE", 
    "_logger", 
    "absolute_import", 
    "app_settings", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "gm_factory", 
    "i18n", 
    "isPlayerAvatar", 
    "logging", 
    "plugins", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AUTOLOADERBOOSTVIEWSOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX", 
    "PROGRESS", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_AutoloaderBoostSoundEvents__EVENTS", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.BATTLE_VIEW_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 133, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.BattleSharedLayoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_PAGE", 
    "CROSSHAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "EXTERNAL_FLASH_SETTINGS", 
    "_CrosshairPanelContainer__clearGunMarkers", 
    "_CrosshairPanelContainer__configure", 
    "_CrosshairPanelContainer__exceptionalFadeIn", 
    "_CrosshairPanelContainer__handleRoleHintToggled", 
    "_CrosshairPanelContainer__setGunMarkers", 
    "_CrosshairPanelContainer__toggleFade", 
    "_addPlugins", 
    "_dispose", 
    "_getPlugins", 
    "_populate", 
    "_setSharedLayout", 
    "as_playSound", 
    "clearDistance", 
    "clearMutableDamage", 
    "createExternalComponent", 
    "createGunMarkers", 
    "getDistance", 
    "getPlugins", 
    "getScale", 
    "getViewID", 
    "getZoom", 
    "guiLoader", 
    "invalidateGunMarkers", 
    "sessionProvider", 
    "setDistance", 
    "setGunMarkerColor", 
    "setHasAmmo", 
    "setMutableDamage", 
    "setPosition", 
    "setScale", 
    "setSettings", 
    "setSize", 
    "setViewID", 
    "setZoom", 
    "startPlugins", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFaded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._setSharedLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.as_playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearDistance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearMutableDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.invalidateGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setGunMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setHasAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasAmmo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setMutableDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "as_addSpeedometerS", 
    "as_autoloaderUpdateS", 
    "as_blinkReloadTimeS", 
    "as_cancelDualGunChargeS", 
    "as_clearAverageDamageS", 
    "as_clearDistanceS", 
    "as_createGunMarkerS", 
    "as_destroyGunMarkerS", 
    "as_hideBoostS", 
    "as_isFadedS", 
    "as_playSound", 
    "as_recreateDeviceS", 
    "as_removeSpeedometerS", 
    "as_runCameraTransitionFxS", 
    "as_setAccuracyStacksProgressS", 
    "as_setAimDamageStageS", 
    "as_setAlternateZoomPositionS", 
    "as_setAmmoStockS", 
    "as_setAutoloaderPercentS", 
    "as_setAutoloaderReloadasPercentS", 
    "as_setAutoloaderReloadingS", 
    "as_setAutoreloaderSurgeStateS", 
    "as_setAuxiliaryRocketLauncherActiveS", 
    "as_setAverageDamageS", 
    "as_setBoostAsPercentS", 
    "as_setBurnoutWarningS", 
    "as_setChargeGunActiveS", 
    "as_setChargeGunStateS", 
    "as_setChargeableBurstModeS", 
    "as_setClipParamsS", 
    "as_setDispersionCircleThicknessS", 
    "as_setDistanceS", 
    "as_setEngineCrushErrorS", 
    "as_setGunMarkerColorS", 
    "as_setGunMarkersIndicatorsS", 
    "as_setHealthS", 
    "as_setIsInControllableReloadS", 
    "as_setLowChargeInitialTimeS", 
    "as_setLowChargeTimeLeftS", 
    "as_setNetSeparatorTypeS", 
    "as_setNetSeparatorVisibleS", 
    "as_setNetTypeS", 
    "as_setNetVisibleS", 
    "as_setReloadBoostBorderBlinkS", 
    "as_setReloadBoostBorderS", 
    "as_setReloadBoostS", 
    "as_setReloadingAsPercentS", 
    "as_setReloadingCounterShownS", 
    "as_setReloadingS", 
    "as_setScaleS", 
    "as_setSecondaryGunMarkerActiveS", 
    "as_setSettingsS", 
    "as_setSharedLayoutS", 
    "as_setShellCalibrationStateS", 
    "as_setShellChangeTimeS", 
    "as_setShotFlyTimesS", 
    "as_setSizeS", 
    "as_setSpeedModeS", 
    "as_setTwinGunMarkerActiveS", 
    "as_setTwinGunMarkerStateS", 
    "as_setViewS", 
    "as_setZoomS", 
    "as_showBoostS", 
    "as_showPenetrationFxS", 
    "as_showShotS", 
    "as_startDualGunChargingS", 
    "as_stopBurnoutWarningS", 
    "as_stopEngineCrushErrorS", 
    "as_updateAmmoStateS", 
    "as_updateBurnoutS", 
    "as_updateDualGunMarkerStateS", 
    "as_updatePlayerInfoS", 
    "as_updateScaleWidgetS", 
    "as_updateSpeedS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_addSpeedometerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxSpeedNormalMode, maxSpeedSpeedMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_autoloaderUpdateS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_blinkReloadTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blinkType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_cancelDualGunChargeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearAverageDamageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, immediate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearDistanceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, immediate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_createGunMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID, linkage, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_destroyGunMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_hideBoostS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_isFadedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_recreateDeviceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offsetX, offsetY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_removeSpeedometerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_runCameraTransitionFxS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAimDamageStageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAmmoStockS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderPercentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, percent, sec, isCritical, isTimerOn, isTimerRed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAverageDamageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBoostAsPercentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, percent, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBurnoutWarningS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunActiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, stacks, isShootBlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeableBurstModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setClipParamsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clipCapacity, burst, reloadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDistanceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setEngineCrushErrorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkerColorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, colorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setHealthS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, percent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setIsInControllableReloadS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTime, lowChargeTime, almostFinishedTime, lowChargeCap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, state, isReplay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, netSeparatorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetTypeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, netType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boostVisible, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingAsPercentS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingCounterShownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setScaleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSharedLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellCalibrationStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellChangeTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quickChangerIsActive, intuitionCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShotFlyTimesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotFlyTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSizeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSpeedModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewId, settingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setZoomS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomStr, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showBoostS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showPenetrationFxS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showShotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_startDualGunChargingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopBurnoutWarningS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateAmmoStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateBurnoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updatePlayerInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateScaleWidgetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateSpeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.DEPTH_OF_Aim

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.invokeRegisterComponentForReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.owner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, owner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExternalFlashSettings(alias, url, rootPath, initCallback)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExternalFlashSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExternalFlashSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.initCallback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.rootPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.FADE_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.InputKeyMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.addPlugins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.removePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_BATTLES_COUNT", 
    "_HINTS_COUNT", 
    "_RoleHelpPlugin__callbackDelayer", 
    "_RoleHelpPlugin__getIsObserver", 
    "_RoleHelpPlugin__handleBattleLoading", 
    "_RoleHelpPlugin__handleLoadView", 
    "_RoleHelpPlugin__handleRoleToggleEvent", 
    "_RoleHelpPlugin__hide", 
    "_RoleHelpPlugin__initSettings", 
    "_RoleHelpPlugin__isActive", 
    "_RoleHelpPlugin__isInDisplayPeriod", 
    "_RoleHelpPlugin__isShown", 
    "_RoleHelpPlugin__isVisible", 
    "_RoleHelpPlugin__settings", 
    "_RoleHelpPlugin__showHint", 
    "_RoleHelpPlugin__vehicleCD", 
    "_getHint", 
    "_sessionProvider", 
    "isActive", 
    "isAvailableInSettings", 
    "isAvailableToShow", 
    "isSuitable", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleLoadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__initSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableInSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.container.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.AutoloaderBoostSoundEvents.play (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.gm_factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.BattleSharedLayoutType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleRoleToggleEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableToShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin.isAvailableInSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__initSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.RoleHelpPlugin._RoleHelpPlugin__handleLoadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeableBurstModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAimDamageStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDispersionCircleThicknessS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showShotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_blinkReloadTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_createGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellChangeTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeInitialTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAlternateZoomPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_cancelDualGunChargeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShellCalibrationStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_runCameraTransitionFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoreloaderSurgeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSpeedModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderBlinkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadBoostBorderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateDualGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAuxiliaryRocketLauncherActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAutoloaderReloadasPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateAmmoStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingCounterShownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setIsInControllableReloadS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setNetSeparatorTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_recreateDeviceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_destroyGunMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkerColorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_clearAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAmmoStockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setGunMarkersIndicatorsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setShotFlyTimesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setClipParamsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAccuracyStacksProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_autoloaderUpdateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateBurnoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_hideBoostS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSecondaryGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setDistanceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_removeSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updatePlayerInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopEngineCrushErrorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setLowChargeTimeLeftS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_startDualGunChargingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setSharedLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setReloadingAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_showPenetrationFxS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setAverageDamageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setZoomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setScaleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_stopBurnoutWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setHealthS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_isFadedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_addSpeedometerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setTwinGunMarkerActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_updateScaleWidgetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setBoostAsPercentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainerMeta.as_setChargeGunStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.AUTOLOADERBOOSTVIEWSOUNDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **INHERITS** -> gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)