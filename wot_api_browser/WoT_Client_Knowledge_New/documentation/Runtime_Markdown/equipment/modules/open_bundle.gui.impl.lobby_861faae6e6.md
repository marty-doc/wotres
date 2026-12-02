# open_bundle.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby
- **Objects:** 33
- **Updated:** 2026-12-02 11:22:19

## Objects

### open_bundle.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EventBannersContainer", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "OpenBundleEventBanner", 
    "absolute_import", 
    "decorators", 
    "event_banner", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "isOpenBundleEntryPointAvailable", 
    "main_view", 
    "notifications", 
    "registerBannerEntryPointValidator", 
    "registerEventBanners", 
    "sounds", 
    "states", 
    "tooltips"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OPEN_BUNDLE_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OpenBundleEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_OpenBundleEventBanner__eventsService", 
    "_OpenBundleEventBanner__getState", 
    "_OpenBundleEventBanner__getText", 
    "_OpenBundleEventBanner__onUpdate", 
    "_OpenBundleEventBanner__openBundle", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Timers and Scheduling

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Timers and Scheduling

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.gui.impl.lobby.isOpenBundleEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.registerEventBanners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.tooltips (Runtime module namespace reference)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.main_view (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.onClick (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.onAppear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.prepare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getText (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner.onDisappear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.EventBannersContainer.getEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.EventBannersContainer.events (Runtime property descriptor)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.states (Runtime module namespace reference)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.notifications (Runtime module namespace reference)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.event_banner (Runtime module namespace reference)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.sounds (Runtime module namespace reference)
- open_bundle.gui.impl.lobby - **IMPORTS** -> open_bundle.gui.impl.lobby.decorators (Runtime module namespace reference)