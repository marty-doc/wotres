# last_stand.skeletons.ls_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.ls_controller
- **Objects:** 35
- **Updated:** 2026-12-02 11:21:39

## Objects

### last_stand.skeletons.ls_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/ls_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "ILSController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_controller.ILSController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.skeletons.ls_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.skeletons.ls_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.skeletons.ls_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.skeletons.ls_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.skeletons.ls_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.skeletons.ls_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.skeletons.ls_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.skeletons.ls_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.skeletons.ls_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.skeletons.ls_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.skeletons.ls_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- last_stand.skeletons.ls_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.skeletons.ls_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.skeletons.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.skeletons.ls_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.skeletons.ls_controller - **IMPORTS** -> typing (Runtime module namespace reference)