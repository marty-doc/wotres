# gui.impl.lobby.tank_setup.interactors.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.base
- **Objects:** 50
- **Updated:** 2026-12-02 11:13:31

## Objects

### gui.impl.lobby.tank_setup.interactors.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseAutoRenewal", 
    "BaseInteractor", 
    "Event", 
    "IItemsCache", 
    "InteractingItem", 
    "NONE_ID", 
    "decorators", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseInteractor__autoRenewal", 
    "_BaseInteractor__createAutoRenewal", 
    "_createAutoRenewal", 
    "_item", 
    "_itemsCache", 
    "affectsTTC", 
    "applyAutoRenewal", 
    "applyQuit", 
    "clear", 
    "confirm", 
    "getAutoRenewal", 
    "getChangedList", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getInteractingItem", 
    "getItem", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "hasItem", 
    "isPlayerLayout", 
    "itemUpdated", 
    "onAcceptComplete", 
    "onRevert", 
    "onSlotAction", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._BaseInteractor__createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, skipApplyAutoRenewal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.itemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, onlyInstalled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_InteractingItem__item", 
    "_itemsCache", 
    "clear", 
    "getItem", 
    "onAcceptComplete", 
    "onItemUpdated", 
    "onRevert", 
    "onSlotAction", 
    "setItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.InteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.InteractingItem.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.InteractingItem.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base - **IMPORTS** -> Event (Runtime module namespace reference)