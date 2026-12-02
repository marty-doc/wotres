# frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl
- **Objects:** 72
- **Updated:** 2026-12-02 10:59:07

## Objects

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "EpicEquipmentsController", 
    "EpicReplayEquipmentController", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "STAGES", 
    "absolute_import", 
    "dependency", 
    "equipment_ctrl", 
    "viewitems", 
    "viewvalues"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "cancel", 
    "resetEquipment", 
    "sessionProvider", 
    "setEquipment", 
    "setServerPrevStage"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_EpicReplayEquipmentController__callbackID", 
    "_EpicReplayEquipmentController__callbackTimeID", 
    "_EpicReplayEquipmentController__percentGetters", 
    "_EpicReplayEquipmentController__percents", 
    "_EpicReplayEquipmentController__resetTimers", 
    "_EpicReplayEquipmentController__tick", 
    "_EpicReplayEquipmentController__tickInSeconds", 
    "_EpicReplayEquipmentController__timeGetters", 
    "_EpicReplayEquipmentController__timeLoop", 
    "_EpicReplayEquipmentController__timeLoopInSeconds", 
    "_EpicReplayEquipmentController__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "getEquipmentByKey", 
    "getEquipmentKey", 
    "resetEquipment", 
    "setEquipment"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, stage, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **INHERITS** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delayable (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)