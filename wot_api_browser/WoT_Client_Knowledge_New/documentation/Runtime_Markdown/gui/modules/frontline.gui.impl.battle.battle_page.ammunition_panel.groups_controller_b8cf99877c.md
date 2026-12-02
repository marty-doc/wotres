# frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller
- **Objects:** 44
- **Updated:** 2026-12-02 10:59:09

## Objects

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FLRespawnAmmunitionGroupsController", 
    "FRONTLINE_GROUPS", 
    "IBattleSessionProvider", 
    "RANDOM_GROUPS", 
    "RespawnAmmunitionGroupsController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FLRespawnAmmunitionGroupsController__sessionProvider", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RespawnAmmunitionGroupsController__sessionProvider", 
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController - **INHERITS** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.FLRespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)