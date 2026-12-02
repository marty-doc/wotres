# messenger.formatters.personal_reserves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.personal_reserves
- **Objects:** 15
- **Updated:** 2026-12-02 11:21:45

## Objects

### messenger.formatters.personal_reserves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/personal_reserves.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GeneralFormatter", 
    "IPersonalReservesExpirableFormatter", 
    "IPersonalReservesFormatter", 
    "PersonalReservesSoonExpirationFormatter", 
    "R", 
    "ReleaseFormatter", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "html"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.GeneralFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtx", 
    "getText", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.SimpleFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.GeneralFormatter.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.GeneralFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.personal_reserves.GeneralFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.GeneralFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.IPersonalReservesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### messenger.formatters.personal_reserves.ReleaseFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.personal_reserves.IPersonalReservesFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.personal_reserves.ReleaseFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.ReleaseFormatter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.personal_reserves.ReleaseFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_reserves.ReleaseFormatter"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.formatters.personal_reserves - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- messenger.formatters.personal_reserves.IPersonalReservesFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.personal_reserves.GeneralFormatter - **INHERITS** -> messenger.formatters.service_channel.SimpleFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.GeneralFormatter.getCtx (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.GeneralFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.GeneralFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.GeneralFormatter.getValues (Runtime class dictionary)
- messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter - **INHERITS** -> messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter - **INHERITS** -> messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.personal_reserves.ReleaseFormatter - **INHERITS** -> messenger.formatters.personal_reserves.IPersonalReservesFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.ReleaseFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.ReleaseFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.ReleaseFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_reserves.ReleaseFormatter.getTitle (Runtime class dictionary)