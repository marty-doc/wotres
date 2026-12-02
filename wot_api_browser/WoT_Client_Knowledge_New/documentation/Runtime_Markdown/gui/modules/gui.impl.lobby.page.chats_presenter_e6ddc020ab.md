# gui.impl.lobby.page.chats_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.chats_presenter
- **Objects:** 132
- **Updated:** 2026-12-02 11:12:46

## Objects

### gui.impl.lobby.page.chats_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/chats_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "ChannelManagementEvent", 
    "ChatModel", 
    "ChatsPresenter", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "ILobbyContext", 
    "LAZY_CHANNEL", 
    "MESSENGER_SCOPE", 
    "MESSENGER_VIEW_ALIAS", 
    "MessageModel", 
    "MessengerEntry", 
    "POP_UP_CRITERIA", 
    "SFViewLoadParams", 
    "ViewComponent", 
    "WindowLayer", 
    "_convertDPItemToModel", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "i18n", 
    "logging", 
    "serverSettingsChangeListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChannelManagementEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MESSAGE_FADING_ENABLED", 
    "REGISTER_BATTLE", 
    "REQUEST_TO_ACTIVATE", 
    "REQUEST_TO_ADD", 
    "REQUEST_TO_CHANGE", 
    "REQUEST_TO_DEACTIVATE", 
    "REQUEST_TO_EXIT", 
    "REQUEST_TO_REMOVE", 
    "REQUEST_TO_SHOW", 
    "UNREGISTER_BATTLE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getMessages", 
    "getMessagesType", 
    "onChatsAction", 
    "onDeleteMessageAction", 
    "onViewMessageAction", 
    "onWindowAnchorPositionUpdated", 
    "setMessages"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatModel.getMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatModel.getMessagesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatModel.setMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_ChatsPresenter__appLoader", 
    "_ChatsPresenter__getChannelsList", 
    "_ChatsPresenter__lobbyContext", 
    "_ChatsPresenter__onChatsAction", 
    "_ChatsPresenter__onDeleteMessageAction", 
    "_ChatsPresenter__onServerSettingChanged", 
    "_ChatsPresenter__onViewMessageAction", 
    "_ChatsPresenter__onWindowAnchorPositionUpdated", 
    "_ChatsPresenter__onWindowMinimize", 
    "_ChatsPresenter__onWindowPopulate", 
    "_ChatsPresenter__requestChange", 
    "_ChatsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__getChannelsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onChatsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onDeleteMessageAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onViewMessageAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__requestChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ChatsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.ChatsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.Configs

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.page.chats_presenter.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.chats_presenter.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.page.chats_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.impl.lobby.page.chats_presenter.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.impl.lobby.page.chats_presenter.MessageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getName", 
    "getOrder", 
    "getPrebattle", 
    "getSelected", 
    "getSystem", 
    "getTooltipId", 
    "getViewed", 
    "setId", 
    "setName", 
    "setOrder", 
    "setPrebattle", 
    "setSelected", 
    "setSystem", 
    "setTooltipId", 
    "setViewed"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.getViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.MessageModel.setViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.MessageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.SFViewLoadParams"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.ViewComponent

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

### gui.impl.lobby.page.chats_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.chats_presenter.ViewComponent"
}

### gui.impl.lobby.page.chats_presenter.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter._convertDPItemToModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.chats_presenter.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

## Relationships

- gui.impl.lobby.page.chats_presenter.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.MessageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setName (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setSystem (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setOrder (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getPrebattle (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setPrebattle (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getName (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getId (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getViewed (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setViewed (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getOrder (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.setId (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.MessageModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.MessageModel.getSystem (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatModel.getMessages (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatModel.getMessagesType (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatModel - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatModel.setMessages (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.chats_presenter.ChannelManagementEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.page.chats_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__requestChange (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onChatsAction (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__getChannelsList (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onViewMessageAction (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowPopulate (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onWindowMinimize (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ChatsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ChatsPresenter._ChatsPresenter__onDeleteMessageAction (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.page.chats_presenter - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.impl.lobby.page.chats_presenter.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.chats_presenter.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.Configs - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.page.chats_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.chats_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)