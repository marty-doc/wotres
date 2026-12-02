# uilogging.wot_plus.logging_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.wot_plus.logging_constants
- **Objects:** 33
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.wot_plus.logging_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/wot_plus/logging_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "Enum", 
    "FEATURE", 
    "InfoPageInfo", 
    "MIN_VIEW_TIME", 
    "PremiumAccountStateStr", 
    "ReservesKeys", 
    "RewardScreenTooltips", 
    "SubscriptionPageKeys", 
    "SubscriptionStateMixinKeys", 
    "WotPlusInfoPageSource", 
    "WotPlusKeys", 
    "WotPlusLogActions", 
    "WotPlusStateStr", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.AccountDashboardFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.AccountDashboardFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.AccountDashboardFeature"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wot_plus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

InfoPageInfo(item, parent_screen)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "item", 
    "parent_screen"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new InfoPageInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new InfoPageInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo.item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.InfoPageInfo.parent_screen

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.logging_constants.InfoPageInfo"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.wot_plus.logging_constants.MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.wot_plus.logging_constants.PremiumAccountStateStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### uilogging.wot_plus.logging_constants.PremiumAccountStateStr._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.PremiumAccountStateStr"
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### uilogging.wot_plus.logging_constants.ReservesKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CREDITS_ACTIVATE", 
    "CREDITS_INFO", 
    "GOLD_ACTIVATE", 
    "GOLD_INFO", 
    "INFO_TOOLTIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.ReservesKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.ReservesKeys"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.RewardScreenTooltips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATTENDANCE_REWARD", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_MOVEMENT", 
    "GOLD_RESERVE", 
    "PASSIVE_CREW_XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### uilogging.wot_plus.logging_constants.RewardScreenTooltips._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.RewardScreenTooltips"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### uilogging.wot_plus.logging_constants.SubscriptionPageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CTA_BUTTON", 
    "INFO_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.SubscriptionPageKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.SubscriptionPageKeys"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PREMIUM", 
    "WOT_PLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusInfoPageSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GOLD_RESERVES", 
    "REWARD_SCREEN", 
    "SHOP", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusInfoPageSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.WotPlusInfoPageSource"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "CLOSE_BUTTON", 
    "DETAILS_BUTTON", 
    "HANGAR", 
    "HEADER_TOOLTIP", 
    "INFO_BUTTON", 
    "RESERVE_AWARD_VIEW", 
    "RESERVE_VIEW", 
    "REWARD_SCREEN", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.WotPlusKeys"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.WotPlusLogActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusStateStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.WotPlusStateStr._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.wot_plus.logging_constants.WotPlusStateStr"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.wot_plus.logging_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.SubscriptionStateMixinKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.WotPlusStateStr - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusStateStr - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.WotPlusStateStr._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.PremiumAccountStateStr - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.PremiumAccountStateStr - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.PremiumAccountStateStr._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.WotPlusKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusKeys - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.WotPlusKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.Enum - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.Enum - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.AccountDashboardFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.AccountDashboardFeature - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.AccountDashboardFeature._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.WotPlusLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusLogActions - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.WotPlusLogActions._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.RewardScreenTooltips - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.RewardScreenTooltips - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.RewardScreenTooltips._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.SubscriptionPageKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.SubscriptionPageKeys - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.SubscriptionPageKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.ReservesKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.ReservesKeys - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.ReservesKeys._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.WotPlusInfoPageSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.WotPlusInfoPageSource - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.WotPlusInfoPageSource._member_type_ (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.InfoPageInfo._replace (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.InfoPageInfo._make (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **DECLARES_PROPERTY** -> uilogging.wot_plus.logging_constants.InfoPageInfo.item (Runtime property descriptor)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **DECLARES_METHOD** -> uilogging.wot_plus.logging_constants.InfoPageInfo._asdict (Runtime class dictionary)
- uilogging.wot_plus.logging_constants.InfoPageInfo - **DECLARES_PROPERTY** -> uilogging.wot_plus.logging_constants.InfoPageInfo.parent_screen (Runtime property descriptor)