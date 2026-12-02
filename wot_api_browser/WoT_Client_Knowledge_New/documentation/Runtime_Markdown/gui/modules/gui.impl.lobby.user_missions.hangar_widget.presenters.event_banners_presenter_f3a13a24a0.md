# gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter
- **Objects:** 158
- **Updated:** 2026-12-02 11:13:46

## Objects

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/event_banners_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "EventBannerModel", 
    "EventBannersContainer", 
    "EventBannersListModel", 
    "EventBannersPresenter", 
    "IEventsService", 
    "IHangarSpace", 
    "LOG_ERROR", 
    "OverlapCtrlMixin", 
    "TYPE_CHECKING", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "_MAX_BANNERS", 
    "_SPACE_CREATED_UPDATE_DELAY", 
    "absolute_import", 
    "dependency", 
    "json"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "APPEAR_NONE", 
    "APPEAR_PENDING", 
    "APPEAR_READY_TO_PLAY", 
    "BG_SIZE_BIG", 
    "BG_SIZE_MEDIUM", 
    "BG_SIZE_SMALL", 
    "_initialize", 
    "getAppearAnimationState", 
    "getBannerState", 
    "getBorderColor", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getHasRewards", 
    "getIconsPath", 
    "getInProgressDescription", 
    "getIntroDescription", 
    "getIsMode", 
    "getName", 
    "getPluginPath", 
    "getShowTimerBeforeEventEnd", 
    "getTimerText", 
    "getTimerValue", 
    "getTitle", 
    "getVideosPath", 
    "setAppearAnimationState", 
    "setBannerState", 
    "setBorderColor", 
    "setEventEndDate", 
    "setEventStartDate", 
    "setHasRewards", 
    "setIconsPath", 
    "setInProgressDescription", 
    "setIntroDescription", 
    "setIsMode", 
    "setName", 
    "setPluginPath", 
    "setShowTimerBeforeEventEnd", 
    "setTimerText", 
    "setTimerValue", 
    "setTitle", 
    "setVideosPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBorderColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIconsPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getInProgressDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIntroDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIsMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getShowTimerBeforeEventEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getVideosPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBorderColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIconsPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setInProgressDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIntroDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIsMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setShowTimerBeforeEventEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setVideosPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getBanners", 
    "getBannersType", 
    "onAppearAnimationPlayed", 
    "onEventClick", 
    "setBanners"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBannersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.setBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "GROUP", 
    "_EventBannersPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_allBannersOnDisappear", 
    "_delayedUpdateAfterSpaceCreated", 
    "_eventsService", 
    "_fillBannerModel", 
    "_finalize", 
    "_getEventEntries", 
    "_getEvents", 
    "_onAppearAnimationPlayed", 
    "_onBannerUpdate", 
    "_onEventClicked", 
    "_onEventsUpdated", 
    "_onLoading", 
    "_onSpaceCreate", 
    "_pickPendingAnimationIfExist", 
    "_rawUpdate", 
    "_updateBanner", 
    "createToolTipContent", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._allBannersOnDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._fillBannerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEventEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onBannerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._pickPendingAnimationIfExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bannerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._updateBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onOverlayStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateViewModelIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateWindowOverlapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.deferUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updMethod, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.initOverlapCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.isUpdateQueued

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.queueUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.readyForAnimations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Events and Handlers, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter._MAX_BANNERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter._SPACE_CREATED_UPDATE_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setPluginPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIsMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setTimerValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventStartDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setShowTimerBeforeEventEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getPluginPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIntroDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventEndDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getHasRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getEventEndDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setHasRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIconsPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setBorderColor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setInProgressDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getBorderColor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setVideosPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getVideosPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getInProgressDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getIntroDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setEventStartDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getShowTimerBeforeEventEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIsMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.setIconsPath (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannerModel.getTimerText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBanners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.setBanners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersListModel.getBannersType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._allBannersOnDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onBannerUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._updateBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._fillBannerModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._pickPendingAnimationIfExist (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._getEventEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter._onEventClicked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)