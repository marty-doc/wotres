# gui.SystemMessages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.SystemMessages
- **Objects:** 34
- **Updated:** 2026-12-02 11:03:48

## Objects

### gui.SystemMessages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/SystemMessages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENCY_TO_SM_TYPE", 
    "CURRENCY_TO_SM_TYPE_DISMANTLING", 
    "Currency", 
    "Enumeration", 
    "ISystemMessages", 
    "ResultMsg", 
    "SM_TYPE", 
    "_getSystemMessages", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "pushI18nMessage", 
    "pushMessage", 
    "pushMessagesFromResult"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.SystemMessages.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### gui.SystemMessages.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.SystemMessages.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.SystemMessages.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.Enumeration"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ResultMsg(success, userMsg, sysMsgType, msgPriority, msgData, auxData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "auxData", 
    "msgData", 
    "msgPriority", 
    "success", 
    "sysMsgType", 
    "userMsg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ResultMsg object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ResultMsg object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.auxData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.msgData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.msgPriority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.success

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.sysMsgType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.ResultMsg.userMsg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages._getSystemMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.pushI18nMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.pushMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.SystemMessages.pushMessagesFromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultMsg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.SystemMessages.ResultMsg - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.sysMsgType (Runtime property descriptor)
- gui.SystemMessages.ResultMsg - **DECLARES_METHOD** -> gui.SystemMessages.ResultMsg._make (Runtime class dictionary)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.msgData (Runtime property descriptor)
- gui.SystemMessages.ResultMsg - **DECLARES_METHOD** -> gui.SystemMessages.ResultMsg._replace (Runtime class dictionary)
- gui.SystemMessages.ResultMsg - **DECLARES_METHOD** -> gui.SystemMessages.ResultMsg._asdict (Runtime class dictionary)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.msgPriority (Runtime property descriptor)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.auxData (Runtime property descriptor)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.userMsg (Runtime property descriptor)
- gui.SystemMessages.ResultMsg - **DECLARES_PROPERTY** -> gui.SystemMessages.ResultMsg.success (Runtime property descriptor)
- gui.SystemMessages - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.SystemMessages.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration.keys (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration.of (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration.all (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration.lookup (Runtime class dictionary)
- gui.SystemMessages.Enumeration - **DECLARES_METHOD** -> gui.SystemMessages.Enumeration.inject (Runtime class dictionary)
- gui.SystemMessages.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.SystemMessages.Currency - **DECLARES_METHOD** -> gui.SystemMessages.Currency.currencyExternalName (Runtime class dictionary)
- gui.SystemMessages.Currency - **DECLARES_METHOD** -> gui.SystemMessages.Currency.currencyInternalName (Runtime class dictionary)
- gui.SystemMessages.Currency - **DECLARES_METHOD** -> gui.SystemMessages.Currency.convertExternal (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.SystemMessages.ISystemMessages - **DECLARES_METHOD** -> gui.SystemMessages.ISystemMessages.init (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages - **DECLARES_PROPERTY** -> gui.SystemMessages.ISystemMessages.proto (Runtime property descriptor)
- gui.SystemMessages.ISystemMessages - **DECLARES_METHOD** -> gui.SystemMessages.ISystemMessages.destroy (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages - **DECLARES_METHOD** -> gui.SystemMessages.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages - **DECLARES_METHOD** -> gui.SystemMessages.ISystemMessages.pushI18nMessage (Runtime class dictionary)