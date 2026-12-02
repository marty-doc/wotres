# fun_random.gui.battle_results.sub_presenters.fun_team_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.sub_presenters.fun_team_stats
- **Objects:** 65
- **Updated:** 2026-12-02 10:59:22

## Objects

### fun_random.gui.battle_results.sub_presenters.fun_team_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BackportContextMenuWindow", 
    "BattleResultsSubPresenter", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FunRandomTeamStats", 
    "FunTeamStatsModel", 
    "FunTeamStatsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.CONTEXT_MENU_HANDLER_TYPE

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_EFFICIENCY", 
    "_packEfficiency"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._PLAYER_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._packEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, efficiencyModel, summarizeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel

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
    "getIsSingleTeamPostbattle", 
    "setAllies", 
    "setEnemies", 
    "setIsSingleTeamPostbattle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAlliesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getIsSingleTeamPostbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setAllies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setEnemies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setIsSingleTeamPostbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CONTEXT_MENU_TYPE", 
    "_FunTeamStatsSubPresenter__connectionMgr", 
    "_FunTeamStatsSubPresenter__getBackportContextMenuData", 
    "_FunTeamStatsSubPresenter__getContextMenuArgs", 
    "_FunTeamStatsSubPresenter__onTeamStatsSorted", 
    "_PACKER_CLS", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getBackportContextMenuData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._PACKER_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.R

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.getPlayerContextMenuArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setAllies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setEnemies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAlliesType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAllies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getIsSingleTeamPostbattle (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemiesType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setIsSingleTeamPostbattle (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.initiateConnection (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isConnected (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setLastLogin (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.connectionMethod (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isDisconnected (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.areaID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.loginName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.disconnect (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.url (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.lastLoginName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.availableHosts (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.databaseID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isStandalone (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getBackportContextMenuData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._PACKER_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats - **INHERITS** -> gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._PLAYER_MODEL_CLS (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats - **DECLARES_METHOD** -> fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._packEfficiency (Runtime class dictionary)