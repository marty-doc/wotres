# last_stand.gui.impl.lobby.ls_entry_point

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.ls_entry_point
- **Objects:** 125
- **Updated:** 2026-12-02 11:20:53

## Objects

### last_stand.gui.impl.lobby.ls_entry_point

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/ls_entry_point.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "EventBannerState", 
    "EventBannerTooltipView", 
    "EventBannersContainer", 
    "IEventsService", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LSEventBanner", 
    "R", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getSettings", 
    "isLSEntryPointAvailable", 
    "setSettings", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_entry_point.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerState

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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EventBannerTooltipView__performanceRisk", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView"
}

**Additional Topics:** User Interface, Events and Handlers

### last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer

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

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService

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

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** User Interface, Entities and Components

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.addArenaIDToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isArenaIDInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.missionsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_entry_point.LAST_STAND_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_LSEventBanner__eventsService", 
    "_LSEventBanner__getState", 
    "_LSEventBanner__onUpdate", 
    "_lsArtefactsCtrl", 
    "_lsCtrl", 
    "_lsDifficultyMissionsCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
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

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### last_stand.gui.impl.lobby.ls_entry_point.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner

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

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### last_stand.gui.impl.lobby.ls_entry_point.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.ls_entry_point.isLSEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_entry_point.setSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- last_stand.gui.impl.lobby.ls_entry_point.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannerTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.updateEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.stopListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.getEntryData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.startListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.IEventsService - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.IEventsService.isAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.introDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner._LSEventBanner__onUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onAppear (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.playAppearAnim (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.isMode (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.borderColor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.bannerState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.inProgressDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.timerValue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.LSEventBanner.onDisappear (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.introDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.iconsPath (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventEndDate (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.eventStartDate (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.isMode (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.borderColor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.hasRewards (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.title (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.bannerState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerValue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.videosPath (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.StandardEventBanner.timerText (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.getEventBanner (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannersContainer.events (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_entry_point - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.EventBannerState - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.EventBannerState._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_entry_point.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)