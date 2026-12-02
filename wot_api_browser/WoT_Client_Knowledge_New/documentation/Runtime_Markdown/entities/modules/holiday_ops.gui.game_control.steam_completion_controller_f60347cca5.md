# holiday_ops.gui.game_control.steam_completion_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.steam_completion_controller
- **Objects:** 27
- **Updated:** 2026-12-02 11:18:34

## Objects

### holiday_ops.gui.game_control.steam_completion_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/steam_completion_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HOSteamCompletionController", 
    "IHolidayOpsTutorialController", 
    "SteamCompletionController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOSteamCompletionController__nyTutorialController", 
    "isLockNotificationManagerNeeded"
  ], 
  "bases": [
    "gui.game_control.account_completion.SteamCompletionController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.canStartTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.inProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.markNameSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.resetCameraToObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.startIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_SteamCompletionController__canSteamShadeShow", 
    "_SteamCompletionController__clear", 
    "_SteamCompletionController__connectionManager", 
    "_SteamCompletionController__onSpaceCreate", 
    "_SteamCompletionController__settingsCore", 
    "_SteamCompletionController__subscribe", 
    "_SteamCompletionController__unsubscribe", 
    "_hangarSpace", 
    "_itemsCache", 
    "_lobbyContext", 
    "_loginManager", 
    "_overlayController", 
    "_wgnpSteamAccCtrl", 
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISteamCompletionController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__canSteamShadeShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController - **INHERITS** -> gui.game_control.account_completion.SteamCompletionController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.steam_completion_controller.HOSteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **INHERITS** -> skeletons.gui.game_control.ISteamCompletionController (Runtime class __bases__)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__onSpaceCreate (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isSteamAccount (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__canSteamShadeShow (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.steam_completion_controller.SteamCompletionController._SteamCompletionController__unsubscribe (Runtime class dictionary)