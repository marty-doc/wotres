# messenger.gui.Scaleform.data.faq_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.data.faq_data
- **Objects:** 42
- **Updated:** 2026-12-02 11:21:49

## Objects

### messenger.gui.Scaleform.data.faq_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/data/faq_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ANSWER_FORMAT", 
    "FAQItem", 
    "FAQList", 
    "IGuiLoader", 
    "OpenLinkEvent", 
    "QUESTION_FORMAT", 
    "R", 
    "SUPPORTED_LINKS_EVENTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_settings", 
    "logging", 
    "namedtuple", 
    "range", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.ANSWER_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

answer_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FAQItem(number, question, answer)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "answer", 
    "number", 
    "question"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FAQItem object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FAQItem object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem.answer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem.number

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQItem.question

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FAQList__buildLinks", 
    "_FAQList__buildList", 
    "_FAQList__findAnswerWithSuffix", 
    "_FAQList__formatLinksInAnswer", 
    "clear", 
    "getItem", 
    "getIterator", 
    "gui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__findAnswerWithSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__formatLinksInAnswer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, answer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.FAQList.getIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.OpenLinkEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.QUESTION_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

question_{0:d}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.gui.Scaleform.data.faq_data.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- messenger.gui.Scaleform.data.faq_data - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.gui.Scaleform.data.faq_data.OpenLinkEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.gui.Scaleform.data.faq_data - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.faq_data.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.range.count (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.range.index (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.range.stop (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.range.start (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.range.step (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.entitiesFactory (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.scale (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.resourceManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.uiLogger (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.formatters (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.layoutManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.windowsManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.systemLocale (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.IGuiLoader.tutorial (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQItem._make (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.FAQItem.question (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.FAQItem.number (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQItem._replace (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQItem._asdict (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.faq_data.FAQItem.answer (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__findAnswerWithSuffix (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__formatLinksInAnswer (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList.getIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList.getItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildLinks (Runtime class dictionary)