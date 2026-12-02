# grinch_common.cgf.presents

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.presents
- **Objects:** 41
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.presents

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/presents.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BIG_PRESENT_POINTS", 
    "BigPresentDeliverableComponent", 
    "CGF", 
    "ComponentProperty", 
    "DeliverableComponent", 
    "DeliveredPresentComponent", 
    "GrinchBigPresentSpawnTarget", 
    "GrinchBotSpawnTarget", 
    "GrinchCaptureRewardSpawnTarget", 
    "GrinchNavmeshPositionHolderComponent", 
    "GrinchNavmeshPositionTrackerComponent", 
    "GrinchPresentCenterSpawnTarget", 
    "GrinchPresentCoreSpawnTarget", 
    "GrinchPresentEarlygameSpawnTarget", 
    "GrinchPresentEarlygameSpawnTargetA", 
    "GrinchPresentEarlygameSpawnTargetB", 
    "GrinchPresentEarlygameSpawnTargetC", 
    "GrinchPresentInAbyss", 
    "GrinchPresentIslandSpawnTarget", 
    "GrinchPresentLategameSpawnTarget", 
    "GrinchPresentMidgameSpawnTarget", 
    "GrinchPresentOutskirtSpawnTarget", 
    "HomebaseComponent", 
    "IsAtHomebaseComponent", 
    "PresentDeliverableComponent", 
    "PresentDeliveryAreaTriggerComponent", 
    "PresentPickupAreaTriggerComponent", 
    "PresentSunflowerHolder", 
    "PresentSunflowerSeed", 
    "SMALL_PRESENT_POINTS", 
    "StolenPresentsComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.presents.BIG_PRESENT_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch_common.cgf.presents.BigPresentDeliverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.DeliverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "amount", 
    "category", 
    "domain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.DeliveredPresentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "amount", 
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.GrinchBigPresentSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchBotSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchCaptureRewardSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_common.cgf.presents.GrinchNavmeshPositionHolderComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "holderVehicleID", 
    "lastActualPosition", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### grinch_common.cgf.presents.GrinchNavmeshPositionTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering, Vehicle Physics and Movement

### grinch_common.cgf.presents.GrinchPresentCenterSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentCoreSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentInAbyss

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentIslandSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentLategameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentMidgameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentOutskirtSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.HomebaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.IsAtHomebaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.PresentDeliverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.PresentDeliveryAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.PresentPickupAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.PresentSunflowerHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "acquire", 
    "category", 
    "count", 
    "domain", 
    "editorTitle", 
    "radius", 
    "release"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.PresentSunflowerHolder.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.presents.PresentSunflowerHolder"
}

### grinch_common.cgf.presents.PresentSunflowerHolder.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.presents.PresentSunflowerHolder"
}

### grinch_common.cgf.presents.PresentSunflowerSeed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.SMALL_PRESENT_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch_common.cgf.presents.StolenPresentsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "amount", 
    "amountBig", 
    "category", 
    "domain", 
    "editorTitle", 
    "increment", 
    "incrementBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.StolenPresentsComponent.increment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.presents.StolenPresentsComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.StolenPresentsComponent.incrementBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.presents.StolenPresentsComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.presents.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.presents.DeliverableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentInAbyss - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.presents.StolenPresentsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.StolenPresentsComponent - **DECLARES_METHOD** -> grinch_common.cgf.presents.StolenPresentsComponent.incrementBig (Runtime class dictionary)
- grinch_common.cgf.presents.StolenPresentsComponent - **DECLARES_METHOD** -> grinch_common.cgf.presents.StolenPresentsComponent.increment (Runtime class dictionary)
- grinch_common.cgf.presents.PresentSunflowerSeed - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetB - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentPickupAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.presents.GrinchBotSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchBigPresentSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentCoreSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.HomebaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.DeliveredPresentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentDeliveryAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentCenterSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchCaptureRewardSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentIslandSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentSunflowerHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentSunflowerHolder - **DECLARES_METHOD** -> grinch_common.cgf.presents.PresentSunflowerHolder.acquire (Runtime class dictionary)
- grinch_common.cgf.presents.PresentSunflowerHolder - **DECLARES_METHOD** -> grinch_common.cgf.presents.PresentSunflowerHolder.release (Runtime class dictionary)
- grinch_common.cgf.presents.GrinchPresentOutskirtSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.presents.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.presents.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.presents.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.presents.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.presents.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.presents.GrinchPresentMidgameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.BigPresentDeliverableComponent - **INHERITS** -> grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.presents.IsAtHomebaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchNavmeshPositionTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchNavmeshPositionHolderComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentLategameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentDeliverableComponent - **INHERITS** -> grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)