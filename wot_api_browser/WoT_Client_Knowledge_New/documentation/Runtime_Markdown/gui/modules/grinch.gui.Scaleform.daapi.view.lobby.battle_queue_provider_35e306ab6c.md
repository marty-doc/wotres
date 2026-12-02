# grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider
- **Objects:** 49
- **Updated:** 2026-12-02 11:00:19

## Objects

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GrinchQueueProvider", 
    "IGrinchController", 
    "IItemsCache", 
    "QueueProvider", 
    "R", 
    "_HTMLTEMP_PLAYERSLABEL", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "makeHtmlString"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_GrinchQueueProvider__grinchCtrl", 
    "_GrinchQueueProvider__itemsCache", 
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "getLayoutStr", 
    "getTankIcon", 
    "getTitle", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._createCommonPlayerString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._isStartButtonDisplayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vClasses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getLayoutStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache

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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_doRequestQueueInfo", 
    "_getRequestQueueInfoParams", 
    "additionalInfo", 
    "forceStart", 
    "getAdditionalParams", 
    "getIconPath", 
    "getLayoutStr", 
    "getQueueType", 
    "getTankIcon", 
    "getTankInfoLabel", 
    "getTankName", 
    "getTitle", 
    "needAdditionalInfo", 
    "processQueueInfo", 
    "requestQueueInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._doRequestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._getRequestQueueInfoParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.additionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.forceStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getAdditionalParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconlabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getLayoutStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankInfoLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.needAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.processQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.R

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

**Additional Topics:** XML and Game Configuration

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider._HTMLTEMP_PLAYERSLABEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

html_templates:lobby/queue/playersLabel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.processQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTitle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getLayoutStr (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTankIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._createCommonPlayerString (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._getRequestQueueInfoParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getAdditionalParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.forceStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankInfoLabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getLayoutStr (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.needAdditionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getQueueType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTitle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.additionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._doRequestQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getIconPath (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.processQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.requestQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.waitForSync (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.items (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.fini (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider - **IMPORTS** -> constants (Runtime module namespace reference)