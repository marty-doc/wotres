# open_bundle.gui.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.constants
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:17

## Objects

### open_bundle.gui.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "GFNotificationTemplates", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "RARE_TAG", 
    "UNIC_NOTIFICATION_TAG", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### open_bundle.gui.constants.OPEN_BUNDLE_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OpenBundleEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.RARE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rare

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.constants.UNIC_NOTIFICATION_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

uniqueNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.gui.constants.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.gui.constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- open_bundle.gui.constants.CONST_CONTAINER - **DECLARES_METHOD** -> open_bundle.gui.constants.CONST_CONTAINER.hasKey (Runtime class dictionary)