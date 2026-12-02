# gui.badges.BadgesCollector

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.badges.BadgesCollector
- **Objects:** 15
- **Updated:** 2026-12-02 11:03:52

## Objects

### gui.badges.BadgesCollector

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/badges/BadgesCollector.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BadgesCollector", 
    "defaultdict", 
    "operator", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BadgesCollector__clear", 
    "_BadgesCollector__isNotReceivedPrefixBadges", 
    "_BadgesCollector__isNotReceivedSuffixBadge", 
    "_BadgesCollector__isReceivedPrefixBadges", 
    "_BadgesCollector__isSuffixAchivedBadge", 
    "_BadgesCollector__preprocessBadges", 
    "getNotReceivedPrefixBadges", 
    "getNotReceivedSuffixBadges", 
    "getReceivedPrefixBadges", 
    "getSuffixAchievedBadges", 
    "updateCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isSuffixAchivedBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__preprocessBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.badges.BadgesCollector.BadgesCollector.getNotReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector.getNotReceivedSuffixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector.getReceivedPrefixBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector.getSuffixAchievedBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.BadgesCollector.updateCollector

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

**Additional Topics:** User Interface

### gui.badges.BadgesCollector.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.badges.BadgesCollector.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.badges.BadgesCollector.defaultdict"
}

**Additional Topics:** User Interface

## Relationships

- gui.badges.BadgesCollector.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.badges.BadgesCollector.defaultdict - **DECLARES_METHOD** -> gui.badges.BadgesCollector.defaultdict.copy (Runtime class dictionary)
- gui.badges.BadgesCollector - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.badges.BadgesCollector.BadgesCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector.getNotReceivedSuffixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector.getReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector.updateCollector (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector.getNotReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__preprocessBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__clear (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector.getSuffixAchievedBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector - **DECLARES_METHOD** -> gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isSuffixAchivedBadge (Runtime class dictionary)
- gui.badges.BadgesCollector - **IMPORTS** -> typing (Runtime module namespace reference)