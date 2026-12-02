# battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip
- **Objects:** 79
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/progression_quest_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseQuestTooltip", 
    "BattleRoyaleProgressionQuestTooltip", 
    "DailyQuestUIDataPacker", 
    "IBattleRoyaleController", 
    "R", 
    "ViewSettings", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getBonusPacker", 
    "packMissionItem", 
    "packQuestBonuses"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getRewardsSortKey", 
    "_getSettings", 
    "_itemsCache", 
    "_onLoading", 
    "_packBonuses", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleProgressionQuestTooltip__battleRoyale", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.packMissionItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getMissionType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.WidgetQuestModel.getCountdown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BaseQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.BattleRoyaleProgressionQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.progression_quest_tooltip.IBattleRoyaleController.getStats (Runtime class dictionary)