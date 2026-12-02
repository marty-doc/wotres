# grinch.gui.impl.battle.abilities_panel_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.abilities_panel_ctrl
- **Objects:** 92
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.abilities_panel_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilitiesPanelCtrl", 
    "AbilityModel", 
    "AbilityTypeEnum", 
    "CommandMapping", 
    "EQUIPMENT_STAGES", 
    "EventsHandler", 
    "GrinchAbilities", 
    "GrinchShells", 
    "IBattleSessionProvider", 
    "TYPE_CHECKING", 
    "_ABILITY_TYPE_BY_EQUIP_NAME", 
    "_AMMO_COUNT", 
    "_AMMO_START_IDX", 
    "_EQUIPMENT_COUNT", 
    "_EQUIPMENT_START_IDX", 
    "_NO_BINDING", 
    "_SHELL_TYPE_BY_SHELL_NAME", 
    "_TOTAL_PANEL_SLOTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getReadableKey", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_getAmmoIdx", 
    "_getEquipmentIdx", 
    "_getEvents", 
    "_getKeyString", 
    "_initModel", 
    "_onClearEquipmentTimers", 
    "_onEquipmentAdded", 
    "_onEquipmentUpdated", 
    "_onGunReloadTimeSet", 
    "_onMappingChanged", 
    "_onShellsAdded", 
    "_updateAbilityModel", 
    "dispose", 
    "sessionProvider", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getAmmoIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEquipmentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getKeyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._initModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onClearEquipmentTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Timers and Scheduling

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onGunReloadTimeSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, state, skipAutoLoader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onShellsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, descriptor, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._updateAbilityModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, updateFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getDuration", 
    "getIsActive", 
    "getIsEnabled", 
    "getIsTargeting", 
    "getKeyBind", 
    "getReloadTime", 
    "getReloadTimeLeft", 
    "getType", 
    "setDuration", 
    "setIsActive", 
    "setIsEnabled", 
    "setIsTargeting", 
    "setKeyBind", 
    "setReloadTime", 
    "setReloadTimeLeft", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getKeyBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setKeyBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BLIZZARD", 
    "DART", 
    "HEAL", 
    "JUMP", 
    "MISSILES", 
    "NONE", 
    "RAGE", 
    "RAM", 
    "REPAIRKIT", 
    "SHELLASSAULT", 
    "SHELLCARRIER", 
    "SHELLSUPPORT", 
    "SONAR", 
    "STEALTH", 
    "TURRET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.abilities_panel_ctrl.GrinchAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.GrinchShells

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SHELL_ASSAULT", 
    "SHELL_CARRIER", 
    "SHELL_SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.abilities_panel_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl._AMMO_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl._AMMO_START_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl._EQUIPMENT_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl._EQUIPMENT_START_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.abilities_panel_ctrl._NO_BINDING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl._TOTAL_PANEL_SLOTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.abilities_panel_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### grinch.gui.impl.battle.abilities_panel_ctrl.getReadableKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.GrinchShells - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.GrinchAbilities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onShellsAdded (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onClearEquipmentTimers (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._initModel (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onMappingChanged (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getEquipmentIdx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._updateAbilityModel (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getKeyString (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._onGunReloadTimeSet (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilitiesPanelCtrl._getAmmoIdx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.impl.battle.abilities_panel_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsEnabled (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsActive (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsEnabled (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setKeyBind (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getKeyBind (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getDuration (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsTargeting (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setDuration (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.setIsActive (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.AbilityModel.getIsTargeting (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.abilities_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)