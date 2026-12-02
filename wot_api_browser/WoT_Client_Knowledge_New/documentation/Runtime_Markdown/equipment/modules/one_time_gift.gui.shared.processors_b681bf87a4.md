# one_time_gift.gui.shared.processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.shared.processors
- **Objects:** 61
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.shared.processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/shared/processors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AsyncDialogConfirmator", 
    "BaseOneTimeGiftRewardProcessor", 
    "BigWorld", 
    "ISystemMessages", 
    "OneTimeGiftAdditionalRewardProcessor", 
    "OneTimeGiftBranchRewardProcessor", 
    "OneTimeGiftCollectorsCompensationProcessor", 
    "OneTimeGiftWDRBranchRewardProcessor", 
    "OneTimeGiftWDRCompensationProcessor", 
    "Processor", 
    "SCH_CLIENT_MSG_TYPE", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "showConfirmSelectionDialog", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_confirm", 
    "_makeConfirm", 
    "getResult"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.AsyncConfirmator"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator._makeConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### one_time_gift.gui.shared.processors.AsyncDialogConfirmator.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.AsyncDialogConfirmator"
}

**Additional Topics:** User Interface, Client-Server Communication, Platform and System Integration

### one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_response", 
    "_systemMessages"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### one_time_gift.gui.shared.processors.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction, User Interface

### one_time_gift.gui.shared.processors.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface

### one_time_gift.gui.shared.processors.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface

### one_time_gift.gui.shared.processors.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface

### one_time_gift.gui.shared.processors.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, User Interface

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getConfirmDialogFunc", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._getConfirmDialogFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor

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

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### one_time_gift.gui.shared.processors.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### one_time_gift.gui.shared.processors.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OTG_ADDITIONAL_REWARDS_RECEIVED", 
    "OTG_COLLECTOR_REWARDS_RECEIVED", 
    "OTG_VEHICLES_RECEIVED", 
    "OTG_WDR_COMPENSATION_RECEIVED", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.processors.Waiting"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.shared.processors._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### one_time_gift.gui.shared.processors.showConfirmSelectionDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- one_time_gift.gui.shared.processors - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.AsyncConfirmator (Runtime class __bases__)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.AsyncDialogConfirmator.getResult (Runtime class dictionary)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.AsyncDialogConfirmator._confirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.AsyncDialogConfirmator - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.AsyncDialogConfirmator._makeConfirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor._response (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor - **INHERITS** -> one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftCollectorsCompensationProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.processors - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.processors.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.cancelCallback (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.isOpened (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.rollback (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.show (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.isResumeLocked (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.snapshort (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.close (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.hide (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.getSuspendedWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.resume (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.isSuspended (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.isVisible (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.suspend (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.getWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting.getWaitingView (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Waiting - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Waiting._Waiting__getWaiting (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor - **INHERITS** -> one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftWDRCompensationProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.ISystemMessages.init (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.processors.ISystemMessages.proto (Runtime property descriptor)
- one_time_gift.gui.shared.processors.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.ISystemMessages.destroy (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.ISystemMessages.pushMessage (Runtime class dictionary)
- one_time_gift.gui.shared.processors.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- one_time_gift.gui.shared.processors.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- one_time_gift.gui.shared.processors - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor - **INHERITS** -> one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftWDRBranchRewardProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor - **INHERITS** -> one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._getConfirmDialogFunc (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftBranchRewardProcessor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor.getPluginsByType (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._Processor__validate (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor.addPlugin (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._errorHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor.request (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor.addPlugins (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._Processor__confirm (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._getResCodeHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.Processor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.Processor._response (Runtime class dictionary)
- one_time_gift.gui.shared.processors - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor - **INHERITS** -> one_time_gift.gui.shared.processors.BaseOneTimeGiftRewardProcessor (Runtime class __bases__)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._successHandler (Runtime class dictionary)
- one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor - **DECLARES_METHOD** -> one_time_gift.gui.shared.processors.OneTimeGiftAdditionalRewardProcessor._request (Runtime class dictionary)