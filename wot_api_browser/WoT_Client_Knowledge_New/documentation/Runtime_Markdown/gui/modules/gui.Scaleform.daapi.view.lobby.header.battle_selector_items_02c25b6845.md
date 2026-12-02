# gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.header.battle_selector_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 112, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "BATTLES_SELECTOR_ITEMS", 
    "BATTLES_SELECTOR_SQUAD_ITEMS", 
    "BattleRoyalePerfProblems", 
    "EPIC_PERF_GROUP", 
    "EpicBattleItem", 
    "GUI_SETTINGS", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "ILobbyContext", 
    "IMapboxController", 
    "IMapsTrainingController", 
    "IRankedBattlesController", 
    "IWinbackController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectorItem", 
    "SpecialSquadItem", 
    "_BattleRoyaleItem", 
    "_BattleRoyaleSquadItem", 
    "_BattleSelectorItems", 
    "_CommandItem", 
    "_DEFAULT_PAN", 
    "_DEFAULT_SQUAD_PAN", 
    "_DisabledSelectorItem", 
    "_EpicTrainingItem", 
    "_EventBattlesItem", 
    "_EventSquadItem", 
    "_MapboxItem", 
    "_MapboxSquadItem", 
    "_MapsTrainingItem", 
    "_R_BATTLE_MENU", 
    "_R_BATTLE_TYPES", 
    "_R_BR_TOURNAMENT_BUTTON", 
    "_R_HEADER_BUTTONS", 
    "_R_ICONS", 
    "_RandomQueueItem", 
    "_RankedItem", 
    "_SimpleSquadItem", 
    "_SpecBattleItem", 
    "_SquadItem", 
    "_SquadSelectorItems", 
    "_StrongholdsItem", 
    "_TrainingItem", 
    "_WinbackQueueItem", 
    "_addBattleRoyaleSquadType", 
    "_addCommandBattleType", 
    "_addEpicBattleType", 
    "_addEpicTrainingBattleType", 
    "_addEventBattlesType", 
    "_addEventSquadType", 
    "_addMapboxBattleType", 
    "_addMapboxSquadType", 
    "_addMapsTrainingBattleType", 
    "_addRandomBattleType", 
    "_addRankedBattleType", 
    "_addRoyaleBattleType", 
    "_addSimpleSquadType", 
    "_addSpecialBattleType", 
    "_addStrongholdsBattleType", 
    "_addTrainingBattleType", 
    "_addWinbackBattleType", 
    "_createItems", 
    "_createSquadSelectorItems", 
    "_g_items", 
    "_g_squadItems", 
    "_getCycleEndsInStr", 
    "_getCycleStartsAtStr", 
    "_getSeasonInfoStr", 
    "_getTillTimeString", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "areSpecBattlesHidden", 
    "backport", 
    "chain", 
    "clear", 
    "create", 
    "dependency", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "getItems", 
    "getSquadItems", 
    "icons", 
    "int2roman", 
    "isDemonstrator", 
    "isDemonstratorExpert", 
    "isStrongholdsEnabled", 
    "logging", 
    "makeTooltip", 
    "mapbox_helpers", 
    "object", 
    "prbEntityProperty", 
    "selectorUtils", 
    "text_styles", 
    "time_utils", 
    "total_ordering", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.BattleRoyalePerfProblems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EPIC_PERF_GROUP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.R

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_data", 
    "_doSelect", 
    "_isDisabled", 
    "_isExtra", 
    "_isKnownBattleType", 
    "_isLocked", 
    "_isNew", 
    "_isSelected", 
    "_isVisible", 
    "_label", 
    "_order", 
    "_selectorType", 
    "_update", 
    "getData", 
    "getFightButtonHighlight", 
    "getFightButtonLabel", 
    "getFormattedLabel", 
    "getHighlightLinkage", 
    "getLabel", 
    "getLargerIcon", 
    "getOrder", 
    "getSelectorType", 
    "getSmallIcon", 
    "getSpecialBGIcon", 
    "getVO", 
    "hasSparksAnimation", 
    "isDemoButtonDisabled", 
    "isDisabled", 
    "isExtra", 
    "isLocked", 
    "isRandomBattle", 
    "isSelected", 
    "isSelectorBtnEnabled", 
    "isShowEventIndication", 
    "isShowNewIndicator", 
    "isVisible", 
    "lobbyContext", 
    "select", 
    "setLocked", 
    "update"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNewbie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNewbie, hasEventIndication)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleRoyaleItem__battleRoyaleController", 
    "_BattleRoyaleItem__getIsVisible", 
    "_BattleRoyaleItem__getPerformanceAlarmStr", 
    "_BattleRoyaleItem__getScheduleStr", 
    "_doSelect", 
    "_update", 
    "getFormattedLabel", 
    "getVO", 
    "isRandomBattle", 
    "isShowEventIndication"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getPerformanceAlarmStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getScheduleStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isShowEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyaleSquadItem__battleRoyaleController", 
    "_update", 
    "getSmallIcon", 
    "getSpecialBGIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSpecialBGIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleSelectorItems__lobbyContext", 
    "_getDefaultPAN", 
    "_winbackController", 
    "allItems", 
    "fini", 
    "getItems", 
    "getSelected", 
    "getVOs", 
    "hasEventIndication", 
    "hasNew", 
    "init", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "isSelected", 
    "select", 
    "update", 
    "validateAccountAttrs"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems._getDefaultPAN

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.allItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getVOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemoButtonEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemonstrator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.validateAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "isRandomBattle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DEFAULT_PAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

random

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DEFAULT_SQUAD_PAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

squad

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_update", 
    "getFightButtonLabel", 
    "getFormattedLabel", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFightButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EventSquadItem__eventBattlesCtrl", 
    "getSmallIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxSquadItem__mapboxCtrl", 
    "_update", 
    "getSmallIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._R_BATTLE_TYPES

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._R_BR_TOURNAMENT_BUTTON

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._R_HEADER_BUTTONS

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._R_ICONS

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_update", 
    "_winbackController", 
    "isDemoButtonDisabled", 
    "isRandomBattle", 
    "isVisible", 
    "setLocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedItem__getAvailabilityStr", 
    "_update", 
    "getFormattedLabel", 
    "getSpecialBGIcon", 
    "isRandomBattle", 
    "isShowEventIndication", 
    "rankedController", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._RankedItem__getAvailabilityStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getSpecialBGIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isShowEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SpecBattleItem__battleRoyaleController", 
    "_SpecBattleItem__battleRoyaleTournamentController", 
    "_update", 
    "getFightButtonLabel", 
    "prbEntity"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.getFightButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createTooltip", 
    "getFormattedLabel", 
    "getPrebattleType", 
    "getSmallIcon", 
    "getVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem._createTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDefaultPAN"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems._getDefaultPAN

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_update", 
    "getFightButtonLabel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem.getFightButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_update", 
    "isDemoButtonDisabled", 
    "isShowEventIndication", 
    "isShowNewIndicator", 
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isDemoButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowNewIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addCommandBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEventBattlesType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addEventSquadType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addMapboxBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addMapboxSquadType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addRandomBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addRoyaleBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._addStrongholdsBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._createItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._createSquadSelectorItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._g_items

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BattleSelectorItems__items", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleSelectorItems__isDemoButtonEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleSelectorItems__isDemonstrator", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleSelectorItems__extraItems", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getCycleEndsInStr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._getTillTimeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items._logger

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

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.areSpecBattlesHidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain"
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.create

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.getSquadItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isDemonstrator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isDemonstratorExpert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.isStrongholdsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.header.battle_selector_items.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem._RankedItem__getAvailabilityStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RankedItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain.from_iterable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.chain.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getPrebattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem._createTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.BattleRoyalePerfProblems - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SimpleSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._TrainingItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EPIC_PERF_GROUP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowNewIndicator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._WinbackQueueItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._CommandItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SpecBattleItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems._getDefaultPAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EpicTrainingItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.allItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.validateAccountAttrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemonstrator (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isDemoButtonEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.hasNew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems.getVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleSelectorItems._getDefaultPAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleSquadItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxSquadItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLargerIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getHighlightLinkage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._isKnownBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSelectorType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isSelectorBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getSpecialBGIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFightButtonHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.hasSparksAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isShowNewIndicator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getPerformanceAlarmStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getScheduleStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._BattleRoyaleItem__getIsVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._BattleRoyaleItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isDemoButtonDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._RandomQueueItem.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._DisabledSelectorItem.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.mapbox.mapbox_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._EventBattlesItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._StrongholdsItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.object.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._SquadSelectorItems (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getPerformanceAlarmStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._EpicBattleItem__getScheduleStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.EpicBattleItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapsTrainingItem.setLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getIsVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.getFormattedLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem.isShowEventIndication (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items._MapboxItem._MapboxItem__getScheduleStr (Runtime class dictionary)