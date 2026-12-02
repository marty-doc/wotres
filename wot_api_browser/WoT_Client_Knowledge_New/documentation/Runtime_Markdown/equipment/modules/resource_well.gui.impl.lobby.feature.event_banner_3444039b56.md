# resource_well.gui.impl.lobby.feature.event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.impl.lobby.feature.event_banner
- **Objects:** 107
- **Updated:** 2026-12-02 11:22:38

## Objects

### resource_well.gui.impl.lobby.feature.event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CallbackDelayer", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IEventsService", 
    "IResourceWellController", 
    "PurchaseMode", 
    "R", 
    "ResourceWell", 
    "ResourceWellEventBanner", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "isBannerSettingSet", 
    "isResourceWellEventBannerAvailable", 
    "setBannerSettings", 
    "showMainWindow", 
    "time_utils"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_EventBannerTooltip__fillEventState", 
    "_EventBannerTooltip__fillEventTime", 
    "_EventBannerTooltip__fillRewards", 
    "_EventBannerTooltip__onEventUpdated", 
    "_EventBannerTooltip__onSettingsChanged", 
    "_EventBannerTooltip__resourceWell", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onEventUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "END_SHOWN", 
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "NOTIFICATIONS", 
    "SETTINGS", 
    "START_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_ResourceWellEventBanner__eventsService", 
    "_ResourceWellEventBanner__getDescriptionText", 
    "_ResourceWellEventBanner__getState", 
    "_ResourceWellEventBanner__onUpdate", 
    "_ResourceWellEventBanner__resourceWell", 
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
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Timers and Scheduling

### resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Timers and Scheduling

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Timers and Scheduling

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.isBannerSettingSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.event_banner.isResourceWellEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.impl.lobby.feature.event_banner.setBannerSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.event_banner.showMainWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

## Relationships

- resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onSettingsChanged (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._getEvents (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillEventTime (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__fillRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerTooltip._EventBannerTooltip__onEventUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.delayCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.destroy (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.CallbackDelayer.stopCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntries (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.stopListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.startListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.IEventsService - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.title (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWell - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannersContainer.events (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.introDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onClick (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventEndDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onAppear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.isMode (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.borderColor (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.timerValue (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.prepare (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.bannerState (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner._ResourceWellEventBanner__getState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.eventStartDate (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.ResourceWellEventBanner.onDisappear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.event_banner.EventBannerState - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.event_banner.EventBannerState._initialize (Runtime class dictionary)