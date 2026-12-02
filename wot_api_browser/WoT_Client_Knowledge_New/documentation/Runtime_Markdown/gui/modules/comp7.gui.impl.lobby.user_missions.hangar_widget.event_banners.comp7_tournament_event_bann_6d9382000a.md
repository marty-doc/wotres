# comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner
- **Objects:** 81
- **Updated:** 2026-12-02 10:58:24

## Objects

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/user_missions/hangar_widget/event_banners/comp7_tournament_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CallbackDelayer", 
    "Comp7TournamentEntryPointTooltip", 
    "Comp7TournamentEventBanner", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IIngameTournamentController", 
    "IngameTournamentState", 
    "IngameTournamentType", 
    "ONE_MINUTE", 
    "R", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "prbEntityProperty"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Damage and Destruction

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7TournamentEntryPointTooltip__ingameTournamentController", 
    "_Comp7TournamentEntryPointTooltip__tournamentStateTooltipStateMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_onStatusTick", 
    "_onStatusUpdated", 
    "_updateState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip"
}

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_BORDER_COLOR", 
    "_Comp7TournamentEventBanner__onTournamentEntryPointUpdated", 
    "_Comp7TournamentEventBanner__tournamentController", 
    "_Comp7TournamentEventBanner__tournamentStateBannerStateMap", 
    "_Comp7TournamentEventBanner__tournamentStateDescriptionMap", 
    "_Comp7TournamentEventBanner__updateEntryPointData", 
    "_Comp7TournamentEventBanner__updateTimerValue", 
    "_TOURNAMENT_TYPE", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "isTournamentEntryPointAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prbEntity", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isTournamentEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

classmethod(function) -> method

Convert a function to be a class method.

A class method receives the class as implicit first argument,
just like an instance method receives the instance.
To declare a class method, use this idiom:

  class C:
      @classmethod
      def f(cls, arg1, arg2, ...):
          ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.
If a class method is called for a derived class, the derived class
object is passed as the implied first argument.

Class methods are different than C++ or Java static methods.
If you want those, see the staticmethod builtin.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getCurrentShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getNextShowmatch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getOfferGiftsToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTokenStoreOpeningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentShowmatchPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.isTournamentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openOfferGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType, overrideOnBackCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.requestTournamentWGCGData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Missions and Objectives, Clans and Team Play, Client-Server Communication, Entities and Components

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.setIsIntroSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, File System and Packages

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, File System and Packages

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.getCurrentLocalServerTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.openShop (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannersContainer.events (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._updateState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEntryPointTooltip._onStatusTick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.title (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.IngameTournamentState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.EventBannerState._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.introDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onAppear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prbEntity (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateTimerValue (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isTournamentEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.inProgressDescription (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__updateEntryPointData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.onDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner.timerText (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.user_missions.hangar_widget.event_banners.comp7_tournament_event_banner.Comp7TournamentEventBanner._Comp7TournamentEventBanner__onTournamentEntryPointUpdated (Runtime class dictionary)