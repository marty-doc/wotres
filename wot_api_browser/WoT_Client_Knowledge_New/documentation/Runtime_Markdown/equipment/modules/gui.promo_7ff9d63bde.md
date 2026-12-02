# gui.promo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.promo
- **Objects:** 7
- **Updated:** 2026-12-02 11:15:52

## Objects

### gui.promo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/promo/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IPromoLogger", 
    "constants", 
    "getPromoConfig", 
    "promo_logger"
  ]
}

**Additional Topics:** User Interface

### gui.promo.IPromoLogger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, User Interface

### gui.promo.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.getPromoConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.promo.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.IPromoLogger - **DECLARES_METHOD** -> gui.promo.IPromoLogger.fini (Runtime class dictionary)
- gui.promo.IPromoLogger - **DECLARES_METHOD** -> gui.promo.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.IPromoLogger - **DECLARES_METHOD** -> gui.promo.IPromoLogger.logAction (Runtime class dictionary)
- gui.promo.IPromoLogger - **DECLARES_METHOD** -> gui.promo.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo - **IMPORTS** -> gui.promo.promo_logger (Runtime module namespace reference)
- gui.promo - **IMPORTS** -> gui.promo.constants (Runtime module namespace reference)