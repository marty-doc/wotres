# gui.impl.lobby.user_missions.hangar_widget.services.events_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services.events_service
- **Objects:** 222
- **Updated:** 2026-12-02 11:13:48

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services.events_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ChallengesEventBanner", 
    "Event", 
    "EventBannersContainer", 
    "EventsService", 
    "IEventsNotificationsController", 
    "IEventsService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IntegratedAuctionEventBanner", 
    "List", 
    "Notifiable", 
    "ONE_DAY", 
    "PM4EventBunner", 
    "QUEUE_TYPE", 
    "SeniorityAwardsEventBanner", 
    "ServiceEvents", 
    "SimpleNotifier", 
    "StrongholdEventBanner", 
    "_EntryPointData", 
    "_HANGAR_ENTRY_POINTS", 
    "_SECONDS_BEFORE_UPDATE", 
    "_logger", 
    "_seniorityAwardsBannerCls", 
    "absolute_import", 
    "chain", 
    "collectBannerEntryPointValidator", 
    "collectSeniorityAwardsBannerClass", 
    "dependency", 
    "g_clanCache", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "getTimestampByStrDate", 
    "getWeightByEventName", 
    "isAuctionEventBannerAvailable", 
    "isChallengesBannerAvailable", 
    "isPM4BannerAvailable", 
    "isStrongholdEventBannerAvailable", 
    "json", 
    "logging", 
    "registerBannerEntryPointValidator", 
    "umgEventsConfigSchema", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_ChallengesEventBanner__challenges", 
    "_ChallengesEventBanner__eventsService", 
    "_ChallengesEventBanner__getState", 
    "_ChallengesEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "inProgressDescription", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "startPersistentListening", 
    "stopPersistentListening", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.stopPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_EventsService__entries", 
    "_EventsService__getCooldownForUpdate", 
    "_EventsService__handleNotifications", 
    "_EventsService__isQueueSelected", 
    "_EventsService__itemsCache", 
    "_EventsService__lobbyContext", 
    "_EventsService__notificationsCtrl", 
    "_EventsService__onCacheResync", 
    "_EventsService__onConfigModelUpdated", 
    "_EventsService__onEventNotification", 
    "_EventsService__onServerSettingsChanged", 
    "_EventsService__onStrongholdEventUpdated", 
    "_EventsService__onUpdateNotify", 
    "_EventsService__onUpdateSettings", 
    "_EventsService__serverSettings", 
    "_EventsService__updateEntries", 
    "_isQueueEnabled", 
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onPrbEntitySwitched", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__getCooldownForUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__handleNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__isQueueSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, removed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onStrongholdEventUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._isQueueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController.getEventsNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_IntegratedAuctionEventBanner__auctionStart", 
    "_IntegratedAuctionEventBanner__eventsService", 
    "_IntegratedAuctionEventBanner__getState", 
    "_IntegratedAuctionEventBanner__getTimeToUpdate", 
    "_IntegratedAuctionEventBanner__onUpdate", 
    "_IntegratedAuctionEventBanner__timeRemaining", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.List"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "NAME", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "introDescription", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_SeniorityAwardsEventBanner__isBannerSettingSet", 
    "_SeniorityAwardsEventBanner__setBannerSetting", 
    "_eventsService", 
    "_getState", 
    "_hasRewardsToClaim", 
    "_onUpdate", 
    "_seniorityCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._hasRewardsToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.isBannerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ServiceEvents__onAccountBecomeNonPlayer", 
    "_ServiceEvents__onLobbyInited", 
    "startListening", 
    "startServiceEvents", 
    "stopListening", 
    "stopServiceEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "NAME", 
    "_StrongholdEventBanner__eventsService", 
    "_StrongholdEventBanner__getCurrentPrimeTime", 
    "_StrongholdEventBanner__getState", 
    "_StrongholdEventBanner__getTimeToNextAction", 
    "_StrongholdEventBanner__isEventActive", 
    "_StrongholdEventBanner__lobbyContext", 
    "_StrongholdEventBanner__onDataFailed", 
    "_StrongholdEventBanner__onServerSettingsChanged", 
    "_StrongholdEventBanner__onUpdate", 
    "_StrongholdEventBanner__settingsCore", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__isEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onDataFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EntryPointData__isValidData", 
    "data", 
    "endDate", 
    "id", 
    "isEarlyDate", 
    "isEnabledByValidator", 
    "isExpiredDate", 
    "isValidData", 
    "isValidDateForCreation", 
    "startDate", 
    "updateValidData", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEarlyDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEnabledByValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isExpiredDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidDateForCreation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.updateValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._HANGAR_ENTRY_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hangarEntryPoints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._SECONDS_BEFORE_UPDATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_WDRSeniorityAwardsEventBanner__getTimeToUpdate", 
    "_WDRSeniorityAwardsEventBanner__oneTimeGiftController", 
    "_getState", 
    "_onUpdate", 
    "createToolTipContent", 
    "eventEndDate", 
    "inProgressDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prepare", 
    "timerValue", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._WDRSeniorityAwardsEventBanner__getTimeToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.isBannerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.collectBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.collectSeniorityAwardsBannerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getTimestampByStrDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getWeightByEventName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isAuctionEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isChallengesBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isPM4BannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isStrongholdEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._WDRSeniorityAwardsEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain.next (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.List - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.List._gorg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__handleNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__isQueueSelected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onStrongholdEventUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__getCooldownForUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._isQueueEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateNotify (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onEventNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEnabledByValidator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isExpiredDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.updateValidData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidDateForCreation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEarlyDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__isEventActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onLobbyInited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service - **IMPORTS** -> Event (Runtime module namespace reference)