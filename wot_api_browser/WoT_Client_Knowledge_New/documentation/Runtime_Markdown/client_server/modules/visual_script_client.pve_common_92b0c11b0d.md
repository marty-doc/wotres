# visual_script_client.pve_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.pve_common
- **Objects:** 76
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.pve_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/pve_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "ClientBattleHUDWidgetSettings", 
    "EDITOR_TYPE", 
    "IBattleSessionProvider", 
    "IS_VS_EDITOR", 
    "IntEnum", 
    "PVEBattleHUDMeta", 
    "PropertySlotSpec", 
    "SLOT_TYPE", 
    "SettingType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "errorVScript", 
    "getPveHudLogger", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.pve_common.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.pve_common.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.pve_common.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.pve_common.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.pve_common.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientBattleHUDWidgetSettings__getSettingValue", 
    "_ClientBattleHUDWidgetSettings__makeSettingsSlot", 
    "_ID_SLOT", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE", 
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotSpec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.ClientBattleHUDWidgetSettings.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### visual_script_client.pve_common.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### visual_script_client.pve_common.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### visual_script_client.pve_common.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### visual_script_client.pve_common.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### visual_script_client.pve_common.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### visual_script_client.pve_common.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.pve_common.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.IntEnum._member_type_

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
  "owner_class": "visual_script_client.pve_common.IntEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.pve_common.PVEBattleHUDMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.PVEBattleHUDMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.PVEBattleHUDMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.PVEBattleHUDMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.pve_common.PVEBattleHUDMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.pve_common.PropertySlotSpec

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaultValue", 
    "editorData", 
    "required", 
    "slotName", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.SettingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GENERAL", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.SettingType._member_type_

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
  "owner_class": "visual_script_client.pve_common.SettingType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.pve_common._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### visual_script_client.pve_common.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.pve_common.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **INHERITS** -> visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta (Runtime class __bases__)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings._execute (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings.blockAspects (Runtime class dictionary)
- visual_script_client.pve_common.ClientBattleHUDWidgetSettings - **DECLARES_METHOD** -> visual_script_client.pve_common.ClientBattleHUDWidgetSettings.validate (Runtime class dictionary)
- visual_script_client.pve_common.PropertySlotSpec - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.SettingType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_common.SettingType - **DECLARES_METHOD** -> visual_script_client.pve_common.SettingType._member_type_ (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pve_common.PVEBattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.pve_common.PVEBattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.pve_common.PVEBattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script_client.pve_common.PVEBattleHUDMeta - **DECLARES_METHOD** -> visual_script_client.pve_common.PVEBattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script_client.pve_common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.pve_common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.pve_common.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- visual_script_client.pve_common.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- visual_script_client.pve_common.IntEnum - **DECLARES_METHOD** -> visual_script_client.pve_common.IntEnum._member_type_ (Runtime class dictionary)
- visual_script_client.pve_common.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.pve_common.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_PROPERTY** -> visual_script_client.pve_common.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.pve_common.IBattleSessionProvider - **DECLARES_METHOD** -> visual_script_client.pve_common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.pve_common.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_common.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._getInitParams (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.onStartScript (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.blockId (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.validate (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._writeLog (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.planName (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._getSlots (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.pve_common.Block - **DECLARES_METHOD** -> visual_script_client.pve_common.Block.captionText (Runtime class dictionary)