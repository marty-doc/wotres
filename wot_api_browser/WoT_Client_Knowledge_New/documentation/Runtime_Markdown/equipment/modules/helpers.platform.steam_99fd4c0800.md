# helpers.platform.steam

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.platform.steam
- **Objects:** 15
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.platform.steam

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/platform/steam.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BasePublishPlatform", 
    "Steam", 
    "SteamPublishPlatform", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.BasePublishPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BasePublishPlatform__eventMgr", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "skeletons.helpers.platform.IPublishPlatform"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.BasePublishPlatform.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.BasePublishPlatform.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.BasePublishPlatform.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.BasePublishPlatform.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.BasePublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SteamPublishPlatform__onGameOverlayActivated", 
    "_SteamPublishPlatform__onMicroTxnAuthorizationResponse", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "helpers.platform.base.BasePublishPlatform"
  ]
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, orderID, authorized)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Security and Validation

### helpers.platform.steam.SteamPublishPlatform.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.SteamPublishPlatform.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.platform.steam.SteamPublishPlatform"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration

### helpers.platform.steam._logger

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

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

## Relationships

- helpers.platform.steam.SteamPublishPlatform - **INHERITS** -> helpers.platform.base.BasePublishPlatform (Runtime class __bases__)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform.fini (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform.init (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onGameOverlayActivated (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform._SteamPublishPlatform__onMicroTxnAuthorizationResponse (Runtime class dictionary)
- helpers.platform.steam.SteamPublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.SteamPublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.steam - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.platform.steam - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.platform.steam.BasePublishPlatform - **INHERITS** -> skeletons.helpers.platform.IPublishPlatform (Runtime class __bases__)
- helpers.platform.steam.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.BasePublishPlatform.fini (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.BasePublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.BasePublishPlatform.init (Runtime class dictionary)
- helpers.platform.steam.BasePublishPlatform - **DECLARES_METHOD** -> helpers.platform.steam.BasePublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.steam - **IMPORTS** -> Steam (Runtime module namespace reference)