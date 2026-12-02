# battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider
- **Objects:** 53
- **Updated:** 2026-12-02 10:57:33

## Objects

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_queue_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleRoyaleQueueProvider", 
    "BattleRoyaleSubMode", 
    "BattleType", 
    "IBattleRoyaleController", 
    "R", 
    "RandomQueueProvider", 
    "_SUBMODE_ID_TO_BATTLE_TYPE", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "prb_getters"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleQueueProvider__battleRoyaleController", 
    "getAdditionalParams", 
    "getIconPath", 
    "getLayoutStr", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getAdditionalParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconlabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getLayoutStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PLATOON", 
    "RANDOMPLATOON", 
    "SOLO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.R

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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._createCommonPlayerString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._isStartButtonDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vClasses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider"
}

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getIconPath (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.processQueueInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getAdditionalParams (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getLayoutStr (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType._member_type_ (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> constants (Runtime module namespace reference)