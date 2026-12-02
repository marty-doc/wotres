# skeletons.gui.shared.promo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.shared.promo
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:48

## Objects

### skeletons.gui.shared.promo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/shared/promo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IPromoLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.shared.promo.IPromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### skeletons.gui.shared.promo.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### skeletons.gui.shared.promo.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, User Interface

### skeletons.gui.shared.promo.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### skeletons.gui.shared.promo.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.shared.promo.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- skeletons.gui.shared.promo.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.promo.IPromoLogger - **DECLARES_METHOD** -> skeletons.gui.shared.promo.IPromoLogger.fini (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger - **DECLARES_METHOD** -> skeletons.gui.shared.promo.IPromoLogger.logTeaserAction (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger - **DECLARES_METHOD** -> skeletons.gui.shared.promo.IPromoLogger.logAction (Runtime class dictionary)
- skeletons.gui.shared.promo.IPromoLogger - **DECLARES_METHOD** -> skeletons.gui.shared.promo.IPromoLogger.getLoggingFuture (Runtime class dictionary)