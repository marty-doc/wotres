# gui.impl.battle.battle_page.ammunition_panel.groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.battle_page.ammunition_panel.groups_controller
- **Objects:** 81
- **Updated:** 2026-12-02 11:06:06

## Objects

### gui.impl.battle.battle_page.ammunition_panel.groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "AmmunitionPanelConstants", 
    "COMMAND_MAPPING", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "PrebattleAmmunitionBlocksController", 
    "PrebattleAmmunitionGroupsController", 
    "PrebattleAmmunitionItemsGroup", 
    "RANDOM_GROUPS", 
    "RespawnAmmunitionBlocksController", 
    "RespawnAmmunitionGroupsController", 
    "_GROUPS_COMMANDS", 
    "absolute_import", 
    "dependency", 
    "getHotKeyList"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_autoCreating", 
    "_controller", 
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "_updateGroupModel", 
    "_vehicle", 
    "createGroupsModels", 
    "finalize", 
    "getCurrentSection", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateGroupModel", 
    "updateGroupSectionModel", 
    "updateGroupsModels", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrebattleAmmunitionBlocksController__currentShellIntCD", 
    "_PrebattleAmmunitionBlocksController__nextShellIntCD", 
    "_PrebattleAmmunitionBlocksController__settingsCore", 
    "_updateShells", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSetupSelectorType", 
    "setupSelector"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_updateConsumables", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.getHotKeyList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

## Relationships

- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables (Runtime class dictionary)