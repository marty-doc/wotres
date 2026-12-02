# gui.server_events.bonuses_wot_plus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.bonuses_wot_plus
- **Objects:** 11
- **Updated:** 2026-12-02 11:16:05

## Objects

### gui.server_events.bonuses_wot_plus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/bonuses_wot_plus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Features", 
    "WotPlusTier", 
    "_FEATURE_TO_BONUS_ORDER_LIST", 
    "_baseArgsProvider", 
    "_getAvailableBonusesForTier", 
    "_updateBonusList", 
    "_updateList", 
    "getAvailableCoreBonuses", 
    "getAvailableProBonuses", 
    "getSubscriptionAvailableBonuses", 
    "getUniqueAvailableProBonuses", 
    "typing", 
    "wotp_b"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "ALL", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDANCE", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_RESERVE", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_CREW_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus._baseArgsProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus._getAvailableBonusesForTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage, tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus._updateBonusList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusList, featureIDList, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus._updateList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusList, bunusClass, bonusArguments)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.getAvailableCoreBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.getAvailableProBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.getSubscriptionAvailableBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.bonuses_wot_plus.getUniqueAvailableProBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.bonuses_wot_plus.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.bonuses_wot_plus - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.bonuses_wot_plus - **IMPORTS** -> gui.server_events.bonuses (Runtime module namespace reference)
- gui.server_events.bonuses_wot_plus.Features - **INHERITS** -> __builtin__.object (Runtime class __bases__)