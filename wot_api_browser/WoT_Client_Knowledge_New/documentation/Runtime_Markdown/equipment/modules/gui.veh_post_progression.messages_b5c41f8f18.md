# gui.veh_post_progression.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.veh_post_progression.messages
- **Objects:** 22
- **Updated:** 2026-12-02 11:17:44

## Objects

### gui.veh_post_progression.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION_TYPES", 
    "ExtendedCurrency", 
    "NotificationPriorityLevel", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "_SPENT_MESSAGES", 
    "_getSlotCategoryName", 
    "backport", 
    "formatExtendedCurrencyValue", 
    "makeAllPairsDiscardMsg", 
    "makeBuyPairMsg", 
    "makeChangeSlotCategoryMsg", 
    "makeDiscardPairsMsg", 
    "makeError", 
    "makeModificationErrorMsg", 
    "makePurchasePerksMsg", 
    "makePurchaseStepsMsg", 
    "makeSetSlotCategoryMsg", 
    "makeSpentString", 
    "makeSuccess", 
    "makeUnlockFeatureMessage", 
    "makeVehiclePostProgressionUnlockMsg", 
    "showWelcomeUnlockMsg"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.ExtendedCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BY_WEIGHT", 
    "FREE_XP", 
    "VEH_XP", 
    "XP"
  ], 
  "bases": [
    "gui.shared.money.Currency"
  ]
}

**Additional Topics:** Progression and Economy, User Interface

### gui.veh_post_progression.messages.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.veh_post_progression.messages.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.messages.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### gui.veh_post_progression.messages.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.messages._getSlotCategoryName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.formatExtendedCurrencyValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface, Localization and Text

### gui.veh_post_progression.messages.makeAllPairsDiscardMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeBuyPairMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepID, modID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeChangeSlotCategoryMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slot, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeDiscardPairsMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, modifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeModificationErrorMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgKey=ResAccessor(resId=111268, path=R.strings.system_messages.vehiclePostProgression.)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makePurchasePerksMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepIDs, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.messages.makePurchaseStepsMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepIDs, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.messages.makeSetSlotCategoryMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeSpentString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeUnlockFeatureMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.messages.makeVehiclePostProgressionUnlockMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.messages.showWelcomeUnlockMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.messages - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.veh_post_progression.messages.ExtendedCurrency - **INHERITS** -> gui.shared.money.Currency (Runtime class __bases__)
- gui.veh_post_progression.messages.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.messages.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.veh_post_progression.messages.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.veh_post_progression.messages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)