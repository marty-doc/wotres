# gui.prb_control.events_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.prb_control.events_dispatcher
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:40

## Objects

### gui.prb_control.events_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/events_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "CHAT", 
    "CYBER_SPORT_ALIASES", 
    "ChannelCarouselEvent", 
    "ChannelManagementEvent", 
    "EVENT_BUS_SCOPE", 
    "EventDispatcher", 
    "FUNCTIONAL_FLAG", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IGameSessionController", 
    "IPlatoonController", 
    "LAZY_CHANNEL", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MENU", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "PreBattleChannelEvent", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TOOLTIP_PRB_DATA", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowLayer", 
    "_CarouselItemCtx", 
    "_EPIC_SCREENS", 
    "_LOCKED_SCREENS", 
    "_defCarouselItemCtx", 
    "backport", 
    "channel_num_gen", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "namedtuple", 
    "sf_lobby", 
    "showHangar", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.CHAT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "CHANNELS_BATTLE_COMMON", 
    "CHANNELS_BATTLE_TEAM", 
    "CHANNELS_CLAN", 
    "CHANNELS_COMMON", 
    "CHANNELS_EPIC_TRAINING", 
    "CHANNELS_NUBS", 
    "CHANNELS_PREBATTLE", 
    "CHANNELS_SPECIAL_BATTLES", 
    "CHANNELS_SQUAD", 
    "CHANNELS_SQUADNOTREADY_TOOLTIP", 
    "CHANNELS_SQUADNOTREADY_TOOLTIP_BODY", 
    "CHANNELS_SQUADNOTREADY_TOOLTIP_HEADER", 
    "CHANNELS_SQUADREADY_TOOLTIP", 
    "CHANNELS_SQUADREADY_TOOLTIP_BODY", 
    "CHANNELS_SQUADREADY_TOOLTIP_HEADER", 
    "CHANNELS_SYSTEM", 
    "CHANNELS_TOURNAMENT", 
    "CHANNELS_TRADING", 
    "CHANNELS_TRAINING", 
    "ERRORS_ADDMODERATORCHATADMIN", 
    "ERRORS_ADDMODERATOROWNER", 
    "ERRORS_BANCHANNELOWNER", 
    "ERRORS_BANCHATADMIN", 
    "ERRORS_BANNED", 
    "ERRORS_BANNEDPERMANENT", 
    "ERRORS_CHATBANNED", 
    "ERRORS_CHATBANNEDPERMANENT", 
    "ERRORS_COMMANDINCOOLDOWN", 
    "ERRORS_DELMODERATORCHATADMIN", 
    "ERRORS_DELMODERATOROWNER", 
    "ERRORS_TIMEINCORRECT", 
    "ERRORS_TOOMANYARGS", 
    "ERRORS_TOOSMALLARGS", 
    "ERRORS_USERBANHIMSELF", 
    "MESSAGES_USERBANNED", 
    "MESSAGES_USERBANNEDPERMANENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.CYBER_SPORT_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.ChannelCarouselEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.ChannelManagementEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EVENT_BUS_SCOPE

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

### gui.prb_control.events_dispatcher.EventDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "_EventDispatcher__addSquadToCarousel", 
    "_EventDispatcher__addStrongholdsToCarousel", 
    "_EventDispatcher__addTournamentToCarousel", 
    "_EventDispatcher__addUnitToCarousel", 
    "_EventDispatcher__addUnitToCarouselCommon", 
    "_EventDispatcher__appLoader", 
    "_EventDispatcher__closeBattleSessionWindow", 
    "_EventDispatcher__closeUnitWindow", 
    "_EventDispatcher__fireEvent", 
    "_EventDispatcher__fireHideEvent", 
    "_EventDispatcher__fireLoadEvent", 
    "_EventDispatcher__fireShowEvent", 
    "_EventDispatcher__getLoadedEvent", 
    "_EventDispatcher__getReadyPrbData", 
    "_EventDispatcher__getTooltipPrbData", 
    "_EventDispatcher__handleAddPreBattleRequest", 
    "_EventDispatcher__handleRemoveRequest", 
    "_EventDispatcher__invalidatePrbEntity", 
    "_EventDispatcher__onViewAddedToContainer", 
    "_EventDispatcher__returnToTrainingRoom", 
    "_EventDispatcher__setPrebattleDispatcher", 
    "_EventDispatcher__showEpicTrainingList", 
    "_EventDispatcher__showEpicTrainingRoom", 
    "_EventDispatcher__showSquadWindow", 
    "_EventDispatcher__showTrainingList", 
    "_EventDispatcher__showTrainingRoom", 
    "_showUnitProgress", 
    "addEpicTrainingToCarousel", 
    "addSpecBattleToCarousel", 
    "addSpecBattlesToCarousel", 
    "addTrainingToCarousel", 
    "app", 
    "dispatchSwitchResult", 
    "fini", 
    "fireAutoInviteReceived", 
    "gameSession", 
    "hideSpecialBattleWindow", 
    "hideUnitProgressInCarousel", 
    "init", 
    "isEpicTrainingLoaded", 
    "isTrainingLoaded", 
    "loadBattleQueue", 
    "loadBattleSessionList", 
    "loadBattleSessionWindow", 
    "loadEpicTrainingList", 
    "loadEpicTrainingRoom", 
    "loadHangar", 
    "loadRanked", 
    "loadRankedUnreachable", 
    "loadSquad", 
    "loadStrongholds", 
    "loadTournaments", 
    "loadTrainingList", 
    "loadTrainingRoom", 
    "loadUnit", 
    "needToLoadHangar", 
    "notifySpecialBattleWindow", 
    "platoonCtrl", 
    "removeEpicTrainingFromCarousel", 
    "removeSpecBattleFromCarousel", 
    "removeSpecBattlesFromCarousel", 
    "removeTrainingFromCarousel", 
    "removeUnitFromCarousel", 
    "restoreBattleSessionList", 
    "sessionProvider", 
    "setSquadTeamReadyInCarousel", 
    "setUnitProgressInCarousel", 
    "showBattleSessionWindow", 
    "showParentControlNotification", 
    "showStrongholdsBattleQueue", 
    "showStrongholdsWindow", 
    "showSwitchPeripheryWindow", 
    "showTournamentQueue", 
    "showTournamentWindow", 
    "showUnitProgressInCarousel", 
    "showUnitWindow", 
    "strongholdsOnTimer", 
    "updateUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addSquadToCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addStrongholdsToCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addTournamentToCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addUnitToCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addUnitToCarouselCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, label, viewAlias, openHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__closeBattleSessionWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__closeUnitWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireHideEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireLoadEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireShowEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getLoadedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getReadyPrbData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getTooltipPrbData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__handleAddPreBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, carouselItemCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__handleRemoveRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__invalidatePrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__onViewAddedToContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__returnToTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__setPrebattleDispatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbDispatcher)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showEpicTrainingList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showEpicTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showSquadWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showTrainingList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher._showUnitProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.addEpicTrainingToCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.addSpecBattleToCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.addSpecBattlesToCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.addTrainingToCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.dispatchSwitchResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.fireAutoInviteReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.EventDispatcher.hideSpecialBattleWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.hideUnitProgressInCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.isEpicTrainingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.isTrainingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.prb_control.events_dispatcher.EventDispatcher.loadBattleSessionList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadBattleSessionWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadEpicTrainingList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadEpicTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.loadRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadRankedUnreachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadSquad

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadStrongholds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadTournaments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadTrainingList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.needToLoadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, modeFlags, aliasToLoad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.notifySpecialBattleWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### gui.prb_control.events_dispatcher.EventDispatcher.removeEpicTrainingFromCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.removeSpecBattleFromCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.removeSpecBattlesFromCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.removeTrainingFromCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.removeUnitFromCarousel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.restoreBattleSessionList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.prb_control.events_dispatcher.EventDispatcher.setSquadTeamReadyInCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, isTeamReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.setUnitProgressInCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.showBattleSessionWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.showParentControlNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.EventDispatcher.showStrongholdsBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.showStrongholdsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.showSwitchPeripheryWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.showTournamentQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.prb_control.events_dispatcher.EventDispatcher.showTournamentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.showUnitProgressInCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.EventDispatcher.showUnitWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.EventDispatcher.strongholdsOnTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.prb_control.events_dispatcher.EventDispatcher.updateUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

### gui.prb_control.events_dispatcher.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.prb_control.events_dispatcher.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Security and Validation

### gui.prb_control.events_dispatcher.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### gui.prb_control.events_dispatcher.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

### gui.prb_control.events_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

### gui.prb_control.events_dispatcher.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

### gui.prb_control.events_dispatcher.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.prb_control.events_dispatcher.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.prb_control.events_dispatcher.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.LAZY_CHANNEL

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.prb_control.events_dispatcher.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.prb_control.events_dispatcher.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Progression and Economy

### gui.prb_control.events_dispatcher.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.MENU"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.POP_UP_CRITERIA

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.PreBattleChannelEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "REQUEST_TO_ADD_PRE_BATTLE_CHANNEL", 
    "REQUEST_TO_REMOVE_PRE_BATTLE_CHANNEL"
  ], 
  "bases": [
    "gui.shared.events.ChannelManagementEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.prb_control.events_dispatcher.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.prb_control.events_dispatcher.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.events_dispatcher.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.prb_control.events_dispatcher.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.prb_control.events_dispatcher.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.prb_control.events_dispatcher.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.prb_control.events_dispatcher.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.prb_control.events_dispatcher.SFViewLoadParams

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.SFViewLoadParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.SPECIAL_CLIENT_WINDOWS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TOOLTIP_PRB_DATA(tooltipId, label)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "tooltipId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TOOLTIP_PRB_DATA object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TOOLTIP_PRB_DATA object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA.tooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.WindowLayer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher._CarouselItemCtx

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_CarouselItemCtx(label, canClose, isNotified, icon, order, criteria, layer, openHandler, readyData, tooltipData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canClose", 
    "criteria", 
    "icon", 
    "isNotified", 
    "label", 
    "layer", 
    "openHandler", 
    "order", 
    "readyData", 
    "tooltipData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _CarouselItemCtx object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _CarouselItemCtx object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.canClose

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.isNotified

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.layer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.openHandler

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.order

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.readyData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._CarouselItemCtx.tooltipData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher._defCarouselItemCtx

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "label", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "canClose", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isNotified", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "icon", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "order", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "criteria", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "layer", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "openHandler", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "readyData", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "tooltipData", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.prb_control.events_dispatcher.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.prb_control.events_dispatcher.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

## Relationships

- gui.prb_control.events_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.events_dispatcher.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher._CarouselItemCtx._make (Runtime class dictionary)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.tooltipData (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.layer (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher._CarouselItemCtx._replace (Runtime class dictionary)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher._CarouselItemCtx._asdict (Runtime class dictionary)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.readyData (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.icon (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.isNotified (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.openHandler (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.canClose (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.label (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.criteria (Runtime property descriptor)
- gui.prb_control.events_dispatcher._CarouselItemCtx - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher._CarouselItemCtx.order (Runtime property descriptor)
- gui.prb_control.events_dispatcher.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getResource (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.RES_ICONS - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.ChannelManagementEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.prb_control.events_dispatcher - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.events_dispatcher.CHAT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.changeSpace (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.createBattle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.attachCursor (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.fini (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.createLobby (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.detachCursor (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.showLobby (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.syncCursor (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.init (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.getApp (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.handleKey (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.prb_control.events_dispatcher - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._make (Runtime class dictionary)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA.label (Runtime property descriptor)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._replace (Runtime class dictionary)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA._asdict (Runtime class dictionary)
- gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.TOOLTIP_PRB_DATA.tooltipId (Runtime property descriptor)
- gui.prb_control.events_dispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.prb_control.events_dispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.prb_control.events_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher._CarouselItemCtx (Instance found in module global namespace)
- gui.prb_control.events_dispatcher.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.prb_control.events_dispatcher.EventDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.hideSpecialBattleWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showUnitProgressInCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.EventDispatcher.app (Runtime property descriptor)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.fini (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getReadyPrbData (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showBattleSessionWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireEvent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.updateUI (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showTrainingList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addStrongholdsToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._showUnitProgress (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addTournamentToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showTrainingRoom (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showSwitchPeripheryWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.init (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showStrongholdsBattleQueue (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showTournamentWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadSquad (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireHideEvent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addUnitToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.setUnitProgressInCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getTooltipPrbData (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addSquadToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.isEpicTrainingLoaded (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.addTrainingToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.removeSpecBattleFromCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.addSpecBattlesToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__handleAddPreBattleRequest (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__closeBattleSessionWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.hideUnitProgressInCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadHangar (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadRankedUnreachable (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadStrongholds (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.removeEpicTrainingFromCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadEpicTrainingList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.needToLoadHangar (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showParentControlNotification (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.fireAutoInviteReceived (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.removeUnitFromCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__returnToTrainingRoom (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__onViewAddedToContainer (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__invalidatePrbEntity (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__setPrebattleDispatcher (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.restoreBattleSessionList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.dispatchSwitchResult (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.removeSpecBattlesFromCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadTrainingList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__handleRemoveRequest (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showUnitWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadEpicTrainingRoom (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireLoadEvent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadUnit (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showStrongholdsWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadTournaments (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.notifySpecialBattleWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__closeUnitWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showEpicTrainingRoom (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.strongholdsOnTimer (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.addSpecBattleToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__fireShowEvent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.setSquadTeamReadyInCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.showTournamentQueue (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showSquadWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadBattleQueue (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadBattleSessionWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadBattleSessionList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__getLoadedEvent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.isTrainingLoaded (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadTrainingRoom (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__addUnitToCarouselCommon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.addEpicTrainingToCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.removeTrainingFromCarousel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher._EventDispatcher__showEpicTrainingList (Runtime class dictionary)
- gui.prb_control.events_dispatcher.EventDispatcher - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.EventDispatcher.loadRanked (Runtime class dictionary)
- gui.prb_control.events_dispatcher.SPECIAL_CLIENT_WINDOWS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.events_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.events_dispatcher.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.events_dispatcher.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.header_level (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.browser_customtitle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.nations (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.tank_params (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.datetime_months_full (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.contextmenu (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.tankmen (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.internetProviderTariff (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.denunciation (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.datetime_months (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.classesShort (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.loading_battletypes (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.internetProviderName (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.levels_roman (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.levels (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.datetime_months_short (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.header_vehicletype (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.prb_control.events_dispatcher.MENU - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.prb_control.events_dispatcher.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IGameSessionController.isAdult (Runtime property descriptor)
- gui.prb_control.events_dispatcher.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.prb_control.events_dispatcher.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.events_dispatcher - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.events_dispatcher.CYBER_SPORT_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.PreBattleChannelEvent - **INHERITS** -> gui.shared.events.ChannelManagementEvent (Runtime class __bases__)
- gui.prb_control.events_dispatcher.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.start (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.prb_control.events_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.prb_control.events_dispatcher.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.startSearch (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.prb_control.events_dispatcher.IPlatoonController - **DECLARES_METHOD** -> gui.prb_control.events_dispatcher.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.prb_control.events_dispatcher.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)