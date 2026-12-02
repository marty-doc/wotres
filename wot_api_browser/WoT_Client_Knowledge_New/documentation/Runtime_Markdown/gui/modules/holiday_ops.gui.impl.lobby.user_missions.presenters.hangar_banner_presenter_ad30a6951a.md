# holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter
- **Objects:** 104
- **Updated:** 2026-12-02 11:19:36

## Objects

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/hangar_banner_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EventBannersContainer", 
    "GladeFirState", 
    "HangarBannerPresenter", 
    "HoHangarBannerModel", 
    "HolidayEventBanner", 
    "HolidayOpsAtmospherePresenter", 
    "IEventsService", 
    "IS_ROMAN_NUMBERS_ALLOWED", 
    "IUserMissionPlugin", 
    "R", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HangarBannerPresenter__eventService", 
    "_PLUGIN_DESTROY_DELAY", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBannerPosition", 
    "_getEvents", 
    "_onBannerUpdated", 
    "_onClick", 
    "_onLoading", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getBannerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onBannerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.isPluginEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCurrentPoints", 
    "getIsRomanNumbersAllowed", 
    "getLevel", 
    "getMaxPoints", 
    "getPosition", 
    "onClick", 
    "setCurrentPoints", 
    "setIsRomanNumbersAllowed", 
    "setLevel", 
    "setMaxPoints", 
    "setPosition"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getIsRomanNumbersAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setIsRomanNumbersAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NAME", 
    "_HolidayEventBanner__eventsService", 
    "_HolidayEventBanner__hoController", 
    "_HolidayEventBanner__onServerSettingsChanged", 
    "_HolidayEventBanner__onUpdate", 
    "createToolTipContent", 
    "fillModel", 
    "getPluginPath", 
    "isEntryPointAvailable", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onDisappear", 
    "onUpdateFinished", 
    "onVisibilityChanged", 
    "playAppearAnim", 
    "prepare", 
    "startPersistentListening", 
    "stopPersistentListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.getPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onUpdateFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.stopPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IS_ROMAN_NUMBERS_ALLOWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PLUGIN_DESTROY_DELAY", 
    "_missionsContainerService", 
    "_onUpdate", 
    "_pendingDestroyCallbackId", 
    "_performUpdate", 
    "cancelPendingUpdates", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._performUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.cancelPendingUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.isPluginEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent"
}

## Relationships

- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.getPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HoHangarBannerModel.setMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.GladeFirState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.stopPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onUpdateFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner._HolidayEventBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onVisibilityChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayEventBanner.onDisappear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.cancelPendingUpdates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.getDependencies (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.isPluginEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IUserMissionPlugin._performUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onBannerUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getBannerPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getDependencies (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.isPluginEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.HangarBannerPresenter.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.hangar_banner_presenter.IEventsService.isAvailable (Runtime property descriptor)