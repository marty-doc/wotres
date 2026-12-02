# last_stand.gui.impl.lobby.tank_setup.interactor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tank_setup.interactor
- **Objects:** 47
- **Updated:** 2026-12-02 11:21:01

## Objects

### last_stand.gui.impl.lobby.tank_setup.interactor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/interactor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionTypes", 
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BigWorld", 
    "ConsumableInteractor", 
    "LSConsumableAutoRenewal", 
    "LSConsumableInteractor", 
    "LSTankSetupConstants", 
    "LSVehicleAutoEquipProcessor", 
    "Processor", 
    "absolute_import", 
    "adisp_process", 
    "decorators", 
    "getLSConsumables"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ActionTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal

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

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIRM_ACTION", 
    "_createAutoRenewal", 
    "confirm", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** Vehicles, User Interface

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSTankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.impl.lobby.tank_setup.interactor.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.interactor.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.impl.lobby.tank_setup.interactor.ActionTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.applyQuit (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.buyMore (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor._request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor.getPluginsByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__validate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._lockedVehicleHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugin (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._successHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._errorHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor.request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugins (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._getResCodeHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.Processor._response (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getInstalledLayout (Runtime class dictionary)