# battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags
- **Objects:** 62
- **Updated:** 2026-12-02 10:57:34

## Objects

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/hangar_quest_flags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_ROYALE_GROUPS_ID", 
    "BaseQuestFlagsGetter", 
    "BattleQuestsFlag", 
    "BattleRoyaleQuestFlagsGetter", 
    "HANGAR_HEADER_QUESTS", 
    "IBattleRoyaleController", 
    "ONE_DAY", 
    "QuestFlagTypes", 
    "R", 
    "_BattleRoyaleQuestsFlag", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getActiveQuestLabel", 
    "icons", 
    "registerQuestFlag", 
    "registerQuestFlags", 
    "showMissionsCategories", 
    "time_utils"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BATTLE_ROYALE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleroyale_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALL_QUEST_FLAGS", 
    "_BaseQuestFlagsGetter__getAllQuestFlags", 
    "_SUPPORTED_FLAGS", 
    "_isQuestFlagsVisible", 
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalCount, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleRoyaleQuestFlagsGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes", 
    "constants_utils.ConstInjector"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.R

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleQuestsFlag__battleRoyaleController", 
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag._getLabelAndFlagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalCount, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.getActiveQuestLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (total, completed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questFlagType, flagCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.showMissionsCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._BattleRoyaleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes._const_type (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter - **DECLARES_METHOD** -> battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleRoyaleQuestFlagsGetter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)