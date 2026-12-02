# battle_royale.gui.prb_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control
- **Objects:** 97
- **Updated:** 2026-12-02 10:57:46

## Objects

### battle_royale.gui.prb_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BattleRoyaleEventBanner", 
    "BattleRoyaleModeSelectorItem", 
    "BattleRoyaleSquadEntity", 
    "BattleRoyaleSquadEntryPoint", 
    "BattleRoyaleStorage", 
    "BattleRoyaleTournamentEntryPoint", 
    "EventBannersContainer", 
    "IBattleRoyaleTournamentController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "StPatrickEventBanner", 
    "absolute_import", 
    "battleButtonTournamentReady", 
    "br_entity", 
    "br_tournament", 
    "currentHangarIsBattleRoyale", 
    "dependency", 
    "entities", 
    "isBattleRoyaleEntryPointAvailable", 
    "isStPatrickEntryPointAvailable", 
    "makeQueueName", 
    "registerBRPrebattles", 
    "registerBannerEntryPointValidator", 
    "registerBattleButtonManualControl", 
    "registerCustomizationHangarDecorator", 
    "registerEntryPoint", 
    "registerLegacyEntryPointByType", 
    "registerModeSelectorItem", 
    "registerPrbStorage", 
    "registerQueueEntity", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType", 
    "storages"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "NAME", 
    "_BattleRoyaleEventBanner__battleRoyaleController", 
    "_BattleRoyaleEventBanner__eventsService", 
    "_onUpdate", 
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
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_BattleRoyaleModeSelectorItem__battleRoyaleController", 
    "_BattleRoyaleModeSelectorItem__brProgression", 
    "_BattleRoyaleModeSelectorItem__fillViewModel", 
    "_BattleRoyaleModeSelectorItem__fillWidgetData", 
    "_BattleRoyaleModeSelectorItem__onTimerTick", 
    "_BattleRoyaleModeSelectorItem__onUpdate", 
    "_BattleRoyaleModeSelectorItem__resetViewModel", 
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "_setModeDescription", 
    "getExtendedCalendarTooltip", 
    "handleInfoPageClick", 
    "hasExtendedCalendarTooltip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillWidgetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onTimerTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Timers and Scheduling, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__resetViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isNewLabelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._setModeDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeStrings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.getExtendedCalendarTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.hasExtendedCalendarTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleSquadEntity__battleRoyaleController", 
    "_VALID_RESTRICTIONS", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "isVehiclesReadyToBattle", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_determineSelection"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.EventBannersContainer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.StPatrickEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NAME", 
    "_onUpdate", 
    "borderColor", 
    "inProgressDescription", 
    "introDescription"
  ], 
  "bases": [
    "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.StPatrickEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.StPatrickEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.StPatrickEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.StPatrickEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.prb_control.battleButtonTournamentReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.currentHangarIsBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.prb_control.isBattleRoyaleEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.isStPatrickEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.makeQueueName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.registerBRPrebattles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerBattleButtonManualControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerCustomizationHangarDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.prb_control.registerUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint._doCreate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity._goToHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity._showUnitActionNames (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsHandler (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createScheduler (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleStorage - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleStorage._determineSelection (Runtime class dictionary)
- battle_royale.gui.prb_control - **IMPORTS** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity (Runtime module namespace reference)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.onClick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.onAppear (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.prepare (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleEventBanner.onDisappear (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.getExtendedCalendarTooltip (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__resetViewModel (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.viewModel (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.hasExtendedCalendarTooltip (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onDisposing (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onTimerTick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._getIsDisabled (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillViewModel (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillWidgetData (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onInitializing (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isNewLabelVisible (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._setModeDescription (Runtime class dictionary)
- battle_royale.gui.prb_control - **IMPORTS** -> battle_royale.gui.prb_control.entities.regular.pre_queue.entity (Runtime module namespace reference)
- battle_royale.gui.prb_control - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.prb_control.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.prb_control.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.prb_control.EventBannersContainer.getEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.prb_control.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.EventBannersContainer.events (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner - **INHERITS** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner (Runtime class __bases__)
- battle_royale.gui.prb_control.StPatrickEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.StPatrickEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner - **DECLARES_METHOD** -> battle_royale.gui.prb_control.StPatrickEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.StPatrickEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.StPatrickEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.StPatrickEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.prb_control - **IMPORTS** -> battle_royale.gui.prb_control.entities (Runtime module namespace reference)
- battle_royale.gui.prb_control - **IMPORTS** -> battle_royale.gui.prb_control.storages (Runtime module namespace reference)
- battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)