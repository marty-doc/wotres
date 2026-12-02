# last_stand.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.shared.event_dispatcher
- **Objects:** 207
- **Updated:** 2026-12-02 11:21:34

## Objects

### last_stand.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "AsyncReturn", 
    "EVENT_BUS_SCOPE", 
    "EventNotificationCommand", 
    "GUI_SETTINGS", 
    "HeroTankPreviewAppearance", 
    "IGuiLoader", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "INotificationWindowController", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LSTankSetupConfirmDialog", 
    "LS_INFO_PAGE_KEY", 
    "LS_INTRO_VIDEO_KEY", 
    "NotificationEvent", 
    "R", 
    "SFViewLoadParams", 
    "UseFading", 
    "VIEW_ALIAS", 
    "ViewID", 
    "Views", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "_getModuleInfoViewName", 
    "_getUrl", 
    "absolute_import", 
    "closeViewsByID", 
    "dependency", 
    "events", 
    "findAndLoadWindow", 
    "g_eventBus", 
    "getLoadedViewByLayoutID", 
    "getSettings", 
    "isHangarLoaded", 
    "isViewLoaded", 
    "selectVehicleInHangar", 
    "selectVehicleInHangarWithFade", 
    "showAbilitiesIncompleteConfirm", 
    "showAttachmentRewardWindow", 
    "showBattleResult", 
    "showBrowserOverlayView", 
    "showDifficultyView", 
    "showHangar", 
    "showHeroTankPreview", 
    "showInfoPage", 
    "showIntroVideo", 
    "showLSShopAll", 
    "showLSShopBundle", 
    "showLootBoxMainView", 
    "showLootBoxMainViewInQueue", 
    "showMetaIntroView", 
    "showModuleInfo", 
    "showNarrationWindowView", 
    "showPromoWindowView", 
    "showRewardPathView", 
    "showShop", 
    "showStageRewardWindow", 
    "showTankSetupConfirmDialog", 
    "showVehiclePreview", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.AccountSettingsKeys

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.shared.event_dispatcher.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle.PreviewAppearance"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

**Additional Topics:** Vehicles, Vehicle Customization, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

**Additional Topics:** Entities and Components, Vehicles, BigWorld Engine, Vehicle Customization

### last_stand.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### last_stand.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.shared.event_dispatcher.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.shared.event_dispatcher.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### last_stand.gui.shared.event_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.LAST_STAND_HANGAR_ALIASES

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.LSTankSetupConfirmDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.LS_INFO_PAGE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPageLastStand

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.LS_INTRO_VIDEO_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsIntroVideo

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.NotificationEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.shared.event_dispatcher.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.event_dispatcher.SFViewLoadParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.UseFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.ViewID"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### last_stand.gui.shared.event_dispatcher._getModuleInfoViewName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher._getUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.closeViewsByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.findAndLoadWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue, windowType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.getLoadedViewByLayoutID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.shared.event_dispatcher.isHangarLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.isViewLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.shared.event_dispatcher.selectVehicleInHangarWithFade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.shared.event_dispatcher.showAbilitiesIncompleteConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showAttachmentRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.shared.event_dispatcher.showBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showDifficultyView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.shared.event_dispatcher.showHeroTankPreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.showInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showIntroVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showLSShopAll

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### last_stand.gui.shared.event_dispatcher.showLSShopBundle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showLootBoxMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showLootBoxMainViewInQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### last_stand.gui.shared.event_dispatcher.showMetaIntroView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.showNarrationWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.shared.event_dispatcher.showPromoWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.shared.event_dispatcher.showRewardPathView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (openFromQuestCard=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Progression and Economy

### last_stand.gui.shared.event_dispatcher.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### last_stand.gui.shared.event_dispatcher.showStageRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### last_stand.gui.shared.event_dispatcher.showTankSetupConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.shared.event_dispatcher.showVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### last_stand.gui.shared.event_dispatcher.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.shared.event_dispatcher.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- last_stand.gui.shared.event_dispatcher.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ViewID - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ViewID._member_type_ (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- last_stand.gui.shared.event_dispatcher.LSTankSetupConfirmDialog - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.useStats (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.eventNames (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.setSetting (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getSetting (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isActive (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBox (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- last_stand.gui.shared.event_dispatcher.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILSController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- last_stand.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.NotificationEvent - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance - **INHERITS** -> CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.UseFading - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.shared.event_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)