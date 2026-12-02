# frontline.constants.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.constants.common
- **Objects:** 16
- **Updated:** 2026-12-02 10:59:00

## Objects

### frontline.constants.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/constants/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmunitionPanelConstants", 
    "EventBannerState", 
    "FRONTLINE_GROUPS", 
    "FrontlineConst", 
    "FrontlineState", 
    "GroupData", 
    "HIDDEN_PARAMS", 
    "PLUS_SIGN", 
    "RANDOM_GROUPS", 
    "SKILL_PARAM_SIGN", 
    "STATES_MAP", 
    "absolute_import"
  ]
}

### frontline.constants.common.AmmunitionPanelConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### frontline.constants.common.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.AmmunitionPanelConstants"
}

**Additional Topics:** User Interface

### frontline.constants.common.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Events and Handlers

### frontline.constants.common.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.EventBannerState"
}

**Additional Topics:** Events and Handlers

### frontline.constants.common.FrontlineConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.constants.common.FrontlineConst._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.FrontlineConst"
}

### frontline.constants.common.FrontlineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.constants.common.FrontlineState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.FrontlineState"
}

### frontline.constants.common.GroupData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GroupData(groupID, sections)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "sections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline.constants.common.GroupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.GroupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.GroupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.GroupData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.constants.common.GroupData"
}

### frontline.constants.common.GroupData.sections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.constants.common.GroupData"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline.constants.common.PLUS_SIGN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

+

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- frontline.constants.common.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.AmmunitionPanelConstants - **DECLARES_METHOD** -> frontline.constants.common.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- frontline.constants.common.GroupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.constants.common.GroupData - **DECLARES_METHOD** -> frontline.constants.common.GroupData._make (Runtime class dictionary)
- frontline.constants.common.GroupData - **DECLARES_PROPERTY** -> frontline.constants.common.GroupData.groupID (Runtime property descriptor)
- frontline.constants.common.GroupData - **DECLARES_METHOD** -> frontline.constants.common.GroupData._replace (Runtime class dictionary)
- frontline.constants.common.GroupData - **DECLARES_METHOD** -> frontline.constants.common.GroupData._asdict (Runtime class dictionary)
- frontline.constants.common.GroupData - **DECLARES_PROPERTY** -> frontline.constants.common.GroupData.sections (Runtime property descriptor)
- frontline.constants.common.FrontlineConst - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.FrontlineConst - **DECLARES_METHOD** -> frontline.constants.common.FrontlineConst._initialize (Runtime class dictionary)
- frontline.constants.common.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.constants.common.EventBannerState - **DECLARES_METHOD** -> frontline.constants.common.EventBannerState._initialize (Runtime class dictionary)
- frontline.constants.common.FrontlineState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.constants.common.FrontlineState - **DECLARES_METHOD** -> frontline.constants.common.FrontlineState._member_type_ (Runtime class dictionary)