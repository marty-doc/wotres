# one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner
- **Objects:** 97
- **Updated:** 2026-12-02 11:22:14

## Objects

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IOneTimeGiftController", 
    "Notifiable", 
    "R", 
    "SeniorityAwardsEventBanner", 
    "SimpleNotifier", 
    "WDRSeniorityAwardsBannerTooltip", 
    "WDRSeniorityAwardsEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getWDRSeniorityAwardsEventBanner", 
    "pushOTGNotAvailableErrorNotification", 
    "registerSeniorityAwardsBannerClass", 
    "registerWDRSeniorityAwardsEventBanner", 
    "showSeniorityAwards", 
    "time_utils"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.HANGAR_ALIASES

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.R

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

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft", 
    "_WDRSeniorityAwardsBannerTooltip__oneTimeGiftController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner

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

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._WDRSeniorityAwardsEventBanner__getTimeToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.isBannerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.getWDRSeniorityAwardsEventBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.pushOTGNotAvailableErrorNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.registerSeniorityAwardsBannerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.registerWDRSeniorityAwardsEventBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.showSeniorityAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.startNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.eventEndDate (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._getState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.timerValue (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._WDRSeniorityAwardsEventBanner__getTimeToUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.events (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)