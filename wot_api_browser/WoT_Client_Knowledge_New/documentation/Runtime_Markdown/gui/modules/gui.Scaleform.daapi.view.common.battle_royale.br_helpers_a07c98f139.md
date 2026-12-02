# gui.Scaleform.daapi.view.common.battle_royale.br_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.battle_royale.br_helpers
- **Objects:** 59
- **Updated:** 2026-12-02 11:00:54

## Objects

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/battle_royale/br_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_ROYALE_SCENE", 
    "BR_PROGRESSION_TOKEN", 
    "BigWorld", 
    "CommandMapping", 
    "IHangarSpaceSwitchController", 
    "ILobbyContext", 
    "ITEM_TYPES", 
    "_getProgressionPointBonus", 
    "_logger", 
    "absolute_import", 
    "canVehicleSpawnBot", 
    "currentHangarIsBattleRoyale", 
    "dependency", 
    "getAvailableNationsNames", 
    "getAvailableVehicleTypes", 
    "getCircularVisionAngle", 
    "getEquipmentById", 
    "getHotKeyInfoListByIndex", 
    "getHotKeyList", 
    "getHotKeyString", 
    "getHotKeysInfo", 
    "getSmokeDataByPredicate", 
    "isAdditionalModule", 
    "isIncorrectVehicle", 
    "logging", 
    "math", 
    "parseIntCompactDescr", 
    "parseSmokeData", 
    "sortQuestsByProgressionPointBonus", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.BATTLE_ROYALE_SCENE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLE_ROYALE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.BR_PROGRESSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img:battle_royale:progression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers._getProgressionPointBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers._logger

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

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.canVehicleSpawnBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.currentHangarIsBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getAvailableNationsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getAvailableVehicleTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getCircularVisionAngle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getEquipmentById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyInfoListByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeysInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getSmokeDataByPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (smokeInfo, predicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.isAdditionalModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level, unlocks, moduleGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.isIncorrectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.parseSmokeData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (smokesInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.sortQuestsByProgressionPointBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)