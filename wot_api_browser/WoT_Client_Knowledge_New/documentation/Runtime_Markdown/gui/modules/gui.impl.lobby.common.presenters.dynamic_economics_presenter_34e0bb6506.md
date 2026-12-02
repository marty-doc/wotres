# gui.impl.lobby.common.presenters.dynamic_economics_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.presenters.dynamic_economics_presenter
- **Objects:** 99
- **Updated:** 2026-12-02 11:11:09

## Objects

### gui.impl.lobby.common.presenters.dynamic_economics_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/presenters/dynamic_economics_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BonusCapsConst", 
    "Configs", 
    "DynamicEconomicsModel", 
    "DynamicEconomicsPresenter", 
    "EVENT_BUS_SCOPE", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "ViewComponent", 
    "_CAPS", 
    "absolute_import", 
    "dependency", 
    "events", 
    "server_settings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.BonusCapsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsCrystalEarnEnabled", 
    "getIsDailyMultipliedXpEnabled", 
    "getIsFreeXpReserveEnabled", 
    "getIsInfiniteAmmo", 
    "setIsCrystalEarnEnabled", 
    "setIsDailyMultipliedXpEnabled", 
    "setIsFreeXpReserveEnabled", 
    "setIsInfiniteAmmo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsCrystalEarnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsDailyMultipliedXpEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsFreeXpReserveEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsInfiniteAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsCrystalEarnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsDailyMultipliedXpEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsFreeXpReserveEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsInfiniteAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.init (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.get (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.check (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter._CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsCrystalEarnEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsDailyMultipliedXpEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsInfiniteAmmo (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsDailyMultipliedXpEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.setIsFreeXpReserveEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsFreeXpReserveEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsCrystalEarnEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.dynamic_economics_presenter.DynamicEconomicsModel.getIsInfiniteAmmo (Runtime class dictionary)