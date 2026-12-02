# gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers
- **Objects:** 61
- **Updated:** 2026-12-02 11:11:45

## Objects

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseConfirmedItemWarning", 
    "ConfirmedItemWarningTypes", 
    "DependsOnDevicesWarning", 
    "GUI_ITEM_TYPE", 
    "IntEnum", 
    "ItemHighlightTypes", 
    "PairModificationsWillBeDemount", 
    "REQ_CRITERIA", 
    "_HIGHLIGHTS_TYPE_TO_CRITERIA", 
    "_OVERLAY_TYPE_TO_CRITERIA", 
    "_equipmentBuiltInCriteria", 
    "_equipmentPlusCriteria", 
    "_optionalDeviceModernizedWithLevelCriteria", 
    "_optionalDeviceSimpleCriteria", 
    "_optionalDeviceTrophyBasicCriteria", 
    "_optionalDeviceTrophyUpgradedCriteria", 
    "getHighlightsTypeByItem", 
    "getOverlayTypeByItem", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEPENDS_ON_DEVICES", 
    "PAIR_MODIFICATIONS_WILL_BE_DEMOUNT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DependsOnDevicesWarning__devicesName", 
    "getDevicesName", 
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getDevicesName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Ballistics and Shells

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._equipmentBuiltInCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._equipmentPlusCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceModernizedWithLevelCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceSimpleCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceTrophyBasicCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceTrophyUpgradedCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.getHighlightsTypeByItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.getOverlayTypeByItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getDevicesName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)