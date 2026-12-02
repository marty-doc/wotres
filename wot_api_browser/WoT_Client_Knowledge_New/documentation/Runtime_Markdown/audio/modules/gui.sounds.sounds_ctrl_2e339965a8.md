# gui.sounds.sounds_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.sounds_ctrl
- **Objects:** 77
- **Updated:** 2026-12-02 11:17:39

## Objects

### gui.sounds.sounds_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/sounds_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EnabledStatus", 
    "GuiAmbientsCtrl", 
    "IGameSessionController", 
    "IItemsCache", 
    "ISoundsController", 
    "SOUND_DEBUG", 
    "SoundGroups", 
    "SoundsController", 
    "_MC", 
    "dependency", 
    "getCurrentSoundSystem", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.EnabledStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED_BY_USER", 
    "ENABLED_DEFAULT", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.EnabledStatus.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.EnabledStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_GuiAmbientsCtrl__onAmbientChanged", 
    "_GuiAmbientsCtrl__onEnvChangeRequested", 
    "_GuiAmbientsCtrl__onGUISpaceEntered", 
    "_GuiAmbientsCtrl__onGUISpaceLeft", 
    "_GuiAmbientsCtrl__onSpaceChanged", 
    "_GuiAmbientsCtrl__onViewDisposed", 
    "_GuiAmbientsCtrl__onViewLoaded", 
    "_GuiAmbientsCtrl__onWindowStatusChanged", 
    "_GuiAmbientsCtrl__registerGFSoundEnv", 
    "_GuiAmbientsCtrl__registerScaleformSoundEnv", 
    "_GuiAmbientsCtrl__removeGFSoundEnv", 
    "_GuiAmbientsCtrl__removeScaleformSoundEnv", 
    "_buildSoundEnv", 
    "_clearSoundEnv", 
    "_restartSounds", 
    "_spaces", 
    "app", 
    "appLoader", 
    "fini", 
    "guiLoader", 
    "hangarSpace", 
    "init", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "stopAllSounds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ambient)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._buildSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundEnvClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._clearSoundEnv

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._restartSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stopAllSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.sounds.sounds_ctrl.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.sounds_ctrl.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.sounds.sounds_ctrl.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.sounds.sounds_ctrl.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.ISoundsController.system

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sounds_ctrl.SOUND_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.sounds.sounds_ctrl.SoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SoundsController__onPremiumChanged", 
    "_SoundsController__setAccountAttrs", 
    "disable", 
    "enable", 
    "fini", 
    "gameSession", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "skeletons.gui.sounds.ISoundsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController._SoundsController__onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.sounds.sounds_ctrl.SoundsController._SoundsController__setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.sounds.sounds_ctrl.SoundsController.system

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sounds_ctrl.getCurrentSoundSystem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.sounds.sounds_ctrl.SoundsController - **INHERITS** -> skeletons.gui.sounds.ISoundsController (Runtime class __bases__)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.enable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.SoundsController.system (Runtime property descriptor)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController.disable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController._SoundsController__onPremiumChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.SoundsController._SoundsController__setAccountAttrs (Runtime class dictionary)
- gui.sounds.sounds_ctrl - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- gui.sounds.sounds_ctrl.ISoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.enable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.ISoundsController.system (Runtime property descriptor)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.ISoundsController.disable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IGameSessionController.isAdult (Runtime property descriptor)
- gui.sounds.sounds_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.sounds.sounds_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.sounds.sounds_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.sounds.sounds_ctrl.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IItemsCache.waitForSync (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IItemsCache.items (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IItemsCache.update (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IItemsCache.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IItemsCache.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.sounds.sounds_ctrl.EnabledStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.EnabledStatus - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.EnabledStatus.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._restartSounds (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_PROPERTY** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.app (Runtime property descriptor)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._clearSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._buildSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stopAllSounds (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded (Runtime class dictionary)