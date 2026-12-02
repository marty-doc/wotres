# gui.platform.wgnp.general.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.wgnp.general.controller
- **Objects:** 29
- **Updated:** 2026-12-02 11:15:02

## Objects

### gui.platform.wgnp.general.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/wgnp/general/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_COUNTRY_CONTEXT", 
    "AccountCountryParams", 
    "AsyncReturn", 
    "GeneralAccountCountryStatus", 
    "IWGNPGeneralRequestController", 
    "StatusesMixin", 
    "WGNPGeneralRequestController", 
    "WGNPRequestController", 
    "createAccountCountryStatusFromResponse", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.ACCOUNT_COUNTRY_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<country>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.wgnp.general.controller.AccountCountryParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "method", 
    "url"
  ], 
  "bases": [
    "gui.platform.base.request.Params"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "country"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.GeneralAccountCountryStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.IWGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.StatusesMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface

### gui.platform.wgnp.general.controller.StatusesMixin._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin._updateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.StatusesMixin.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.StatusesMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
    "gui.platform.wgnp.base.controller.WGNPRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPGeneralRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.WGNPRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "lobbyContext", 
    "settings"
  ], 
  "bases": [
    "gui.platform.base.controller.PlatformRequestController", 
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.WGNPRequestController._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.WGNPRequestController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.controller.WGNPRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.wgnp.general.controller.createAccountCountryStatusFromResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.general.controller.GeneralAccountCountryStatus - **DECLARES_PROPERTY** -> gui.platform.wgnp.general.controller.GeneralAccountCountryStatus.country (Runtime property descriptor)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController - **INHERITS** -> gui.platform.base.statuses.controller_mixin.StatusesMixin (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController - **INHERITS** -> gui.platform.wgnp.base.controller.WGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPGeneralRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPGeneralRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.WGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.IWGNPGeneralRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.wgnp.general.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController - **INHERITS** -> gui.platform.base.controller.PlatformRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.wgnp.general.controller.WGNPRequestController - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.WGNPRequestController._request (Runtime class dictionary)
- gui.platform.wgnp.general.controller.WGNPRequestController - **DECLARES_PROPERTY** -> gui.platform.wgnp.general.controller.WGNPRequestController.settings (Runtime property descriptor)
- gui.platform.wgnp.general.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.wgnp.general.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.wgnp.general.controller.AccountCountryParams - **INHERITS** -> gui.platform.base.request.Params (Runtime class __bases__)
- gui.platform.wgnp.general.controller.StatusesMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.wgnp.general.controller.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_PROPERTY** -> gui.platform.wgnp.general.controller.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._start (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.wgnp.general.controller.StatusesMixin - **DECLARES_METHOD** -> gui.platform.wgnp.general.controller.StatusesMixin._checkStatusTokens (Runtime class dictionary)