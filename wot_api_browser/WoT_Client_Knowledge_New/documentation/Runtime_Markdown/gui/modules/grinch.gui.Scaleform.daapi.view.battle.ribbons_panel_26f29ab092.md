# grinch.gui.Scaleform.daapi.view.battle.ribbons_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.ribbons_panel
- **Objects:** 41
- **Updated:** 2026-12-02 11:00:18

## Objects

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_EFFICIENCY_TYPES", 
    "BattleRibbonsPanel", 
    "GRINCH_BATTLE_EFFICIENCY_TYPES", 
    "GrinchRibbonsPanel", 
    "R", 
    "TYPE_CHECKING", 
    "_RIBBON_SOUNDS_ENABLED", 
    "_SOUNDS", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "ribbons_aggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BATTLE_EFFICIENCY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_BattleRibbonsPanel__addRibbon", 
    "_BattleRibbonsPanel__checkControllingOwnVehicle", 
    "_BattleRibbonsPanel__checkUserPreferences", 
    "_BattleRibbonsPanel__invalidateRibbon", 
    "_BattleRibbonsPanel__onGUIVisibilityChanged", 
    "_BattleRibbonsPanel__onRibbonAdded", 
    "_BattleRibbonsPanel__onRibbonUpdated", 
    "_BattleRibbonsPanel__playSound", 
    "_BattleRibbonsPanel__setUserPrefference", 
    "_BattleRibbonsPanel__setupView", 
    "_BattleRibbonsPanel__updateRibbon", 
    "_canBeShown", 
    "_dispose", 
    "_getRibbonFormatter", 
    "_getRibbonsConfig", 
    "_onSettingsChanged", 
    "_populate", 
    "_processDelayedRibbons", 
    "_shouldShowRibbon", 
    "addVehicleInfo", 
    "getBattleEventsSettingsToBattleEfficiencyTypes", 
    "getCtrlScope", 
    "isVisible", 
    "onChange", 
    "onHide", 
    "onShow", 
    "sessionProvider", 
    "settingsCore", 
    "updateVehiclesInfo", 
    "userPreferences"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GRINCH_BATTLE_EFFICIENCY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_CAUSED_DAMAGE", 
    "DAMAGED_BY_BLIZZARD", 
    "DAMAGED_BY_DART", 
    "DAMAGED_BY_SNOWSTORM", 
    "DART_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_RECEIVED", 
    "PRESENTS_DELIVERY", 
    "RAGE", 
    "SONAR_CAUSED_DAMAGE", 
    "SONAR_DAMAGE", 
    "TURRET_DEALT_DAMAGE", 
    "TURRET_DESTROYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SHOW_GRINCH_RIBBON_BLEED_SOUND_NOTIFICATION", 
    "_SHOW_GRINCH_RIBBON_HEAL_SOUND_NOTIFICATION", 
    "_SHOW_GRINCH_RIBBON_SNOWSTORM_SOUND_NOTIFICATION", 
    "_SOUND_NOTIFICATIONS", 
    "_getNotification", 
    "_getRibbonsConfig", 
    "_playSound", 
    "onChange", 
    "onShow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getRibbonsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.R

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_panel._RIBBON_SOUNDS_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GRINCH_BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getNotification (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel.onChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.GrinchRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel.BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)