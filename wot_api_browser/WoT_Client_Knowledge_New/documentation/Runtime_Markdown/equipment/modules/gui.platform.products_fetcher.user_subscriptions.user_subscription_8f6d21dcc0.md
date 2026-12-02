# gui.platform.products_fetcher.user_subscriptions.user_subscription

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.products_fetcher.user_subscriptions.user_subscription
- **Objects:** 16
- **Updated:** 2026-12-02 11:14:59

## Objects

### gui.platform.products_fetcher.user_subscriptions.user_subscription

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/user_subscriptions/user_subscription.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BILLING_PERIOD_DAYS_MAP", 
    "Dict", 
    "Enum", 
    "SUBSCRIPTION_CANCEL_STATUSES", 
    "SubscriptionRequestPlatform", 
    "SubscriptionStatus", 
    "UserSubscription", 
    "WotPlusPeriodicityEnum", 
    "_logger", 
    "getTimestampFromISO", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STEAM", 
    "UNKNOWN", 
    "WG_PLATFORM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription.loadFromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subscriptionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "P12MONTHS", 
    "P6MONTHS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases, Timers and Scheduling

### gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum._member_type_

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
  "owner_class": "gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.user_subscriptions.user_subscription.getTimestampFromISO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeISO)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.Enum._convert (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionStatus._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.UserSubscription.loadFromData (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.Dict._gorg (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.WotPlusPeriodicityEnum._member_type_ (Runtime class dictionary)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform - **DECLARES_METHOD** -> gui.platform.products_fetcher.user_subscriptions.user_subscription.SubscriptionRequestPlatform._member_type_ (Runtime class dictionary)