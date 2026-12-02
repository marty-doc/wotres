# gui.Scaleform.daapi.view.battle.shared.markers2d.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.manager
- **Objects:** 208
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BATTLE_VIEW_ALIASES", 
    "BattleReplay", 
    "CallbackDelayer", 
    "CommonMarkerType", 
    "DEPTH_OF_VehicleMarker", 
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "GUI", 
    "GUI_SETTINGS", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "InputKeyMode", 
    "KillCamMarkersManager", 
    "MapZonesPlugin", 
    "MarkerPlugin", 
    "MarkerType", 
    "MarkersManager", 
    "MarkersManagerEvent", 
    "PluginsCollection", 
    "R", 
    "ROOT_SWF_CONSTANTS", 
    "SoftException", 
    "VehicleMarkersManagerMeta", 
    "_STICKY_MARKER_RADIUS_SCALE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isPlayerAvatar", 
    "logging", 
    "plugins", 
    "vehicle_plugins", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.BATTLE_VIEW_ALIASES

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.DEPTH_OF_VehicleMarker

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.invokeRegisterComponentForReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.owner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, owner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExternalFlashSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExternalFlashSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.initCallback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.rootPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.INVALID_MARKER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.InputKeyMode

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesPlugin__addMarkerToZone", 
    "_MapZonesPlugin__destroyMarkers", 
    "_MapZonesPlugin__removeMarkerFromZone", 
    "_MapZonesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__destroyMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_createMarkerWithMatrix", 
    "_createMarkerWithPosition", 
    "_destroyMarker", 
    "_invokeMarker", 
    "_setMarkerActive", 
    "_setMarkerBoundEnabled", 
    "_setMarkerLocationOffset", 
    "_setMarkerMatrix", 
    "_setMarkerObjectInFocus", 
    "_setMarkerPlanarCullEnabled", 
    "_setMarkerPosition", 
    "_setMarkerRenderInfo", 
    "_setMarkerSticky", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "sessionProvider", 
    "setVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerBoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPlanarCullEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.setVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__addCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionProvider, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__removeCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginName, startPlugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._createCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._isMarkerHoveringEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._updateMarkerStickyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.canvas

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isIBCEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isStickyEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.markerIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.onMarkerBeingHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setActiveCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorBlindFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorsSchemes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSchemes, colorBlindSchemes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPivotAtCamera)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMinScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, inFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setScaleProps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setShowExInfoFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.updateCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent.getMarkersManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.addPlugins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.removePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ROOT_SWF_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setColorBlindS", 
    "as_setColorSchemesS", 
    "as_setMarkerDurationS", 
    "as_setMarkerSettingsS", 
    "as_setShowExInfoFlagS", 
    "as_updateMarkersSettingsS", 
    "onMarkerBeingHovered"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorBlindS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorSchemesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSchemes, colorBlindSchemes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerDurationS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setShowExInfoFlagS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_updateMarkersSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.onMarkerBeingHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager._STICKY_MARKER_RADIUS_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager._logger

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.manager.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **INHERITS** -> gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.canvas (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._createCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.markerIds (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setShowExInfoFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorBlindS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setColorSchemesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_setMarkerDurationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.onMarkerBeingHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.VehicleMarkersManagerMeta.as_updateMarkersSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MapZonesPlugin._MapZonesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.ROOT_SWF_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.CommonMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.manager - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins (Runtime module namespace reference)