# resource_well_personality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well_personality
- **Objects:** 41
- **Updated:** 2026-12-02 11:22:40

## Objects

### resource_well_personality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well_personality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "EventBannersContainer", 
    "ResourceWellEventBanner", 
    "ResourceWellRewardHandler", 
    "absolute_import", 
    "fini", 
    "init", 
    "isResourceWellEventBannerAvailable", 
    "preInit", 
    "registerAwardControllerHandlers", 
    "registerBannerEntryPointValidator", 
    "registerResourceWellController", 
    "registerResourceWellMessengerFormatter", 
    "registerResourceWellNotifications", 
    "registerResourceWellOpenTabWebApi", 
    "registerResourceWellScaleform", 
    "start"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.EventBannersContainer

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

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner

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

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.ResourceWellEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Timers and Scheduling

### resource_well_personality.ResourceWellEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Timers and Scheduling

### resource_well_personality.ResourceWellRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well_personality.ResourceWellRewardHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellRewardHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well_personality.ResourceWellRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well_personality.ResourceWellRewardHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well_personality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.isResourceWellEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Resources and Configuration

### resource_well_personality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.registerAwardControllerHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration

### resource_well_personality.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.registerResourceWellController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Resources and Configuration

### resource_well_personality.registerResourceWellMessengerFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well_personality.registerResourceWellNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well_personality.registerResourceWellOpenTabWebApi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_well_personality.registerResourceWellScaleform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well_personality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- resource_well_personality.ResourceWellRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- resource_well_personality.ResourceWellRewardHandler - **DECLARES_METHOD** -> resource_well_personality.ResourceWellRewardHandler._showAward (Runtime class dictionary)
- resource_well_personality.ResourceWellRewardHandler - **DECLARES_METHOD** -> resource_well_personality.ResourceWellRewardHandler._needToShowAward (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.introDescription (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner.onClick (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.eventEndDate (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner.onAppear (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.isMode (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.borderColor (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.timerValue (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner.prepare (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.bannerState (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner.createToolTipContent (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getState (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_PROPERTY** -> resource_well_personality.ResourceWellEventBanner.eventStartDate (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner - **DECLARES_METHOD** -> resource_well_personality.ResourceWellEventBanner.onDisappear (Runtime class dictionary)
- resource_well_personality.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well_personality.EventBannersContainer - **DECLARES_METHOD** -> resource_well_personality.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer - **DECLARES_METHOD** -> resource_well_personality.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer - **DECLARES_METHOD** -> resource_well_personality.EventBannersContainer.getEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer - **DECLARES_METHOD** -> resource_well_personality.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- resource_well_personality.EventBannersContainer - **DECLARES_PROPERTY** -> resource_well_personality.EventBannersContainer.events (Runtime property descriptor)