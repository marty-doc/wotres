# last_stand.gui.scaleform.daapi.view.battle.ribbons_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.ribbons_panel
- **Objects:** 58
- **Updated:** 2026-12-02 11:21:23

## Objects

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/ribbons_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_EVENTS", 
    "BattleRibbonsPanel", 
    "BigWorld", 
    "CallbackDelayer", 
    "DAMAGE_SOURCE", 
    "LSBattleRibbonsPanel", 
    "LS_BATTLE_EFFICIENCY_TYPES", 
    "R", 
    "_DELAYED_RIBBONS_UPDATE_PERIOD", 
    "absolute_import", 
    "backport", 
    "getVehicleRole", 
    "ribbons_aggregator", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BATTLE_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BASE_CAPTURE", 
    "BASE_CAPTURE_DROP", 
    "BLOCKED_DAMAGE", 
    "CREW_PERKS", 
    "ENEMIES_STUN", 
    "ENEMY_ASSIST_STUN", 
    "ENEMY_BURNING", 
    "ENEMY_CRITICAL_HIT", 
    "ENEMY_DETECTION", 
    "ENEMY_DETECTION_DAMAGE", 
    "ENEMY_HP_DAMAGE", 
    "ENEMY_KILL", 
    "ENEMY_RAM_ATTACK", 
    "ENEMY_TRACK_DAMAGE", 
    "ENEMY_WORLD_COLLISION", 
    "EVENT_NAME", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "SHOW_IN_BATTLE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel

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

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer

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

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.DAMAGE_SOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_LSBattleRibbonsPanel__setUserSettings", 
    "_canBeShown", 
    "_delayedRibbonsUpdate", 
    "_dispose", 
    "_getRibbonFormatter", 
    "_getRibbonsConfig", 
    "_onPostMortemSwitched", 
    "_onRespawnBaseMoving", 
    "_onSettingsChanged", 
    "_populate", 
    "_shouldShowRibbon", 
    "aggregator", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._LSBattleRibbonsPanel__setUserSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._delayedRibbonsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._shouldShowRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.aggregator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LS_BATTLE_EFFICIENCY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "LS_AOE_BURN", 
    "LS_AOE_DAMAGE", 
    "LS_AOE_DAMAGE_RECEIVED", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DMG_VAMPIRE", 
    "LS_DMG_VAMPIRE_RECEIVED", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_HEAL_SITUATIONAL", 
    "LS_MODULES_DAMAGE_BLOCKED", 
    "LS_NITRO_ACTIVATED", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_REPAIR", 
    "LS_REPAIR_BY_OTHER", 
    "LS_REPAIR_OTHER", 
    "LS_REPAIR_VEHICLE_BY_OBELISK", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.R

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

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel._DELAYED_RIBBONS_UPDATE_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.DAMAGE_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.aggregator (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._LSBattleRibbonsPanel__setUserSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._canBeShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._delayedRibbonsUpdate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LSBattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BATTLE_EVENTS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.LS_BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.battle.ribbons_aggregator (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.ribbons_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)