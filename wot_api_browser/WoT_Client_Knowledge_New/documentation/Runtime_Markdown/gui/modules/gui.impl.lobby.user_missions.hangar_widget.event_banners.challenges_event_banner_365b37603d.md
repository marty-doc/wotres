# gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner
- **Objects:** 95
- **Updated:** 2026-12-02 11:13:43

## Objects

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ChallengeTokenType", 
    "ChallengesBannerTooltip", 
    "ChallengesEventBanner", 
    "ChallengesMissions", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IChallengesController", 
    "IEventsService", 
    "IItemsCache", 
    "R", 
    "StandardEventBanner", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getSettings", 
    "isChallengesBannerAvailable", 
    "setSettings", 
    "showChallenges", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengeTokenType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "ATTEMPT", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChallengesBannerTooltip__challenges", 
    "_ChallengesBannerTooltip__eventsCache", 
    "_ChallengesBannerTooltip__fillInfo", 
    "_ChallengesBannerTooltip__getTimer", 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.stopPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.HANGAR_ALIASES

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.TIME_BEFORE_END_OF_EXPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86460

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.isChallengesBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.showChallenges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesMissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengeTokenType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.isAvailable (Runtime property descriptor)