# frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics
- **Objects:** 68
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BackportContextMenuWindow", 
    "BattleResultsSubPresenter", 
    "BattleTeamStatsModel", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FrontlineTeamEfficiency", 
    "FrontlineTeamStatisticsSubPresenter", 
    "IConnectionManager", 
    "R", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "getPlayerContextMenuArgs", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow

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

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel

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

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAlliesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setSortingColumn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "getAdditionalStatModel", 
    "packModel", 
    "packPlayer", 
    "packVehStatistics"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._PLAYER_INFO_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._packSortingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.getAdditionalStatModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isTeamAttacker, key, val1, val2)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packVehStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, playerModel, summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontlineTeamStatisticsSubPresenter__connectionMgr", 
    "_FrontlineTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.getPlayerContextMenuArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._packSortingParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._PLAYER_INFO_PACKER (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packPlayer (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packVehStatistics (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.getAdditionalStatModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._PLAYER_MODEL_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setAllies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setEnemies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAlliesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAllies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setSortingColumn (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemiesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getSortingColumn (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.initiateConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isConnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setLastLogin (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.connectionMethod (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.areaID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.loginName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.disconnect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.url (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.lastLoginName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.availableHosts (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.databaseID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isStandalone (Runtime class dictionary)