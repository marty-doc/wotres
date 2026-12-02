# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics
- **Objects:** 67
- **Updated:** 2026-12-02 10:58:42

## Objects

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/team_statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BackportContextMenuWindow", 
    "BattleResultsSubPresenter", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "Comp7LightTeamEfficiency", 
    "Comp7LightTeamStatisticsSubPresenter", 
    "Comp7LightTeamStatsModel", 
    "IConnectionManager", 
    "R", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "getPlayerContextMenuArgs", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_STATS_PACKER", 
    "_packEfficiency", 
    "_packSortingParams", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._STATS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightTeamStatisticsSubPresenter__connectionMgr", 
    "_Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAllies", 
    "getAlliesType", 
    "getEnemies", 
    "getEnemiesType", 
    "getSortingColumn", 
    "setAllies", 
    "setEnemies", 
    "setSortingColumn"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getAlliesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getEnemiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.getPlayerContextMenuArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.BackportContextMenuWindow._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setAllies (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setEnemies (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getAlliesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getEnemies (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getAllies (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.setSortingColumn (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getEnemiesType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatsModel.getSortingColumn (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._packSortingParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._PLAYER_INFO_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._STATS_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._PLAYER_MODEL_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency.packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamEfficiency._packEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.Comp7LightTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.initiateConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isConnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.serverUserName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setLastLogin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.connectionMethod (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isDisconnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.areaID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.loginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.disconnect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.url (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.lastLoginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.availableHosts (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.databaseID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.peripheryID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.team_statistics.IConnectionManager.isStandalone (Runtime class dictionary)