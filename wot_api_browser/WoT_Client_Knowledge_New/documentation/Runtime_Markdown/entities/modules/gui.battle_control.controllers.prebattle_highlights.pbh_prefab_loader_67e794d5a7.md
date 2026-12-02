# gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader
- **Objects:** 102
- **Updated:** 2026-12-02 11:04:10

## Objects

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_prefab_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "Enum", 
    "IBattleSessionProvider", 
    "IPetSystemController", 
    "Math", 
    "PBHPrefabLoader", 
    "PetsConsts", 
    "PrefabLoaderStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getPbhAnchorData", 
    "getPbhPetAnchorGo", 
    "getPbhSpacePrefab", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Damage and Destruction

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Visual Effects, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Animation, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PBHPrefabLoader__getPetBattlePrefabByID", 
    "_PBHPrefabLoader__loadPets", 
    "_PBHPrefabLoader__onPrefabLoaded", 
    "_PBHPrefabLoader__petController", 
    "_PBHPrefabLoader__sessionProvider", 
    "_PBHPrefabLoader__togglePBHSpacePrefab", 
    "clear", 
    "loadPBHPrefab", 
    "reset", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__loadPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.loadPBHPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PetsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PET", 
    "PETS", 
    "PET_BATTLE_PREFAB", 
    "PET_BONUSES", 
    "PET_BONUS_IDS", 
    "PET_BREED", 
    "PET_EVENTS", 
    "PET_EVENT_IDS", 
    "PET_ID", 
    "PET_NAMES", 
    "PET_NAMES_DEFAULT", 
    "PET_NAMES_DEFAULT_LOCKED", 
    "PET_NAMES_UNLOCKED", 
    "PET_NOT_IN_SHOP", 
    "PET_PREFAB", 
    "PET_PRICE", 
    "PET_SYNERGY_GROUP_ID", 
    "PET_TYPE", 
    "STOCK_NAMES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "INITIAL", 
    "LOADED", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader._logger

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

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhAnchorData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhPetAnchorGo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.getPbhSpacePrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petProxy (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.commandSender (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.showEventView (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.buyPet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.requester (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.changePet (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PetsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.status (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader.loadPBHPrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PBHPrefabLoader._PBHPrefabLoader__loadPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.PrefabLoaderStatus._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.pbh_prefab_loader - **IMPORTS** -> Math (Runtime module namespace reference)