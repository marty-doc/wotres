# optional_bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/optional_bonuses
- **Objects:** 74
- **Updated:** 2026-12-02 11:22:24

## Objects

### optional_bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/optional_bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "BONUS_MERGERS", 
    "BonusItemsCache", 
    "BonusNodeAcceptor", 
    "DEEP_CHECKERS", 
    "ITEM_INVENTORY_CHECKERS", 
    "LOOTBOX_TOKEN_PREFIX", 
    "NodeVisitor", 
    "ProbabilityVisitor", 
    "RENT_ITEM_INVENTORY_CHECKERS", 
    "SKIP_INVENTORY_CHANGE_CHECKERS", 
    "SoftException", 
    "StripVisitor", 
    "TrackVisitor", 
    "_packTrack", 
    "_trackIterator", 
    "absolute_import", 
    "basestring", 
    "componentConfigAdapter", 
    "copy", 
    "getCustomizationItem", 
    "iteritems", 
    "itervalues", 
    "listitems", 
    "random", 
    "time", 
    "typing", 
    "viewitems", 
    "xrange", 
    "zip"
  ]
}

### optional_bonuses.BonusItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getFinalizedCache", 
    "getRawData", 
    "isInventoryChanged", 
    "isItemExists", 
    "onItemAccepted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.BonusItemsCache.getFinalizedCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.getRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.isInventoryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (account, itemsCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.isItemExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.onItemAccepted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusNodeAcceptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BonusNodeAcceptor__increaseProbabilityStage", 
    "_BonusNodeAcceptor__initCounters", 
    "_BonusNodeAcceptor__resetFlags", 
    "_BonusNodeAcceptor__updateDropInGroupLimits", 
    "_BonusNodeAcceptor__updateProbabilityStages", 
    "accept", 
    "depthCheck", 
    "getBonusCache", 
    "getCounters", 
    "getCurrentProbabilityStage", 
    "getDropInGroupInfo", 
    "getLoggingInfo", 
    "getNodesForVisit", 
    "getProbabilityStages", 
    "getStagesInfo", 
    "getTrackedByNameSections", 
    "getUseBonusProbability", 
    "getUsedLimits", 
    "isAcceptable", 
    "isBonusExists", 
    "isBonusExistsCheckers", 
    "isBonusesInSameGroupAlreadyPicked", 
    "isBonusesInSameGroupAlreadyPickedCheckers", 
    "isLimitReached", 
    "isSectionTrackedByNameLimitReached", 
    "reuse", 
    "updateBonusCache", 
    "updateBonusCacheHandlers", 
    "updateBonusesInSameGroup", 
    "updateBonusesInSameGroupHandlers", 
    "updateTrackedByNameSections"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__increaseProbabilityStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__initCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** Statistics and Analytics, XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__resetFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateDropInGroupLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateProbabilityStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.depthCheck

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getBonusCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** Statistics and Analytics, XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getCurrentProbabilityStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getDropInGroupInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getLoggingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getNodesForVisit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getProbabilityStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getStagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getTrackedByNameSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Vehicle Physics and Movement

### optional_bonuses.BonusNodeAcceptor.getUseBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.getUsedLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.isAcceptable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.isBonusExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.isBonusesInSameGroupAlreadyPicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.isLimitReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.isSectionTrackedByNameLimitReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNodeProperties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Vehicle Physics and Movement

### optional_bonuses.BonusNodeAcceptor.reuse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.updateBonusCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.updateBonusesInSameGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.BonusNodeAcceptor.updateTrackedByNameSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusNodeProperties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Vehicle Physics and Movement

### optional_bonuses.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### optional_bonuses.NodeVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_walkSubsection", 
    "beforeWalk", 
    "onAllOf", 
    "onGroup", 
    "onMergeValue", 
    "onOneOf", 
    "walkBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor._walkSubsection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, bonusSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### optional_bonuses.NodeVisitor.beforeWalk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, bonusSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor.onMergeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, name, value, isLeaf)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.NodeVisitor.walkBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.NodeVisitor"
}

**Additional Topics:** XML and Game Configuration

### optional_bonuses.ProbabilityVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ProbabilityVisitor__trackChoice", 
    "beforeWalk", 
    "getBonusTrack", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### optional_bonuses.ProbabilityVisitor._ProbabilityVisitor__trackChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.ProbabilityVisitor.beforeWalk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, bonusSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.getBonusTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.ProbabilityVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### optional_bonuses.StripVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ValuesMerger", 
    "_StripVisitor__getShownProbability", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### optional_bonuses.StripVisitor.ValuesMerger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor._StripVisitor__getShownProbability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.TrackVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.TrackVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.TrackVisitor"
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.TrackVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.TrackVisitor"
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.TrackVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.TrackVisitor"
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses._packTrack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (track)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses._trackIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedTrack)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### optional_bonuses.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### optional_bonuses.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### optional_bonuses.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (custType, custID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### optional_bonuses.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### optional_bonuses.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### optional_bonuses.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### optional_bonuses.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### optional_bonuses.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "optional_bonuses.zip"
}

## Relationships

- optional_bonuses.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses - **IMPORTS** -> random (Runtime module namespace reference)
- optional_bonuses.BonusNodeAcceptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.isBonusesInSameGroupAlreadyPicked (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__increaseProbabilityStage (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getUsedLimits (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.isBonusExists (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.updateBonusesInSameGroup (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateProbabilityStages (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.updateBonusCache (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getDropInGroupInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.isAcceptable (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateDropInGroupLimits (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getBonusCache (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getCounters (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.isSectionTrackedByNameLimitReached (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__initCounters (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getLoggingInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.updateTrackedByNameSections (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getProbabilityStages (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getCurrentProbabilityStage (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.reuse (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.depthCheck (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getStagesInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.accept (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.isLimitReached (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__resetFlags (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getUseBonusProbability (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getNodesForVisit (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor - **DECLARES_METHOD** -> optional_bonuses.BonusNodeAcceptor.getTrackedByNameSections (Runtime class dictionary)
- optional_bonuses.TrackVisitor - **INHERITS** -> optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.TrackVisitor - **DECLARES_METHOD** -> optional_bonuses.TrackVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.TrackVisitor - **DECLARES_METHOD** -> optional_bonuses.TrackVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.TrackVisitor - **DECLARES_METHOD** -> optional_bonuses.TrackVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- optional_bonuses.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses.zip - **DECLARES_METHOD** -> optional_bonuses.zip.next (Runtime class dictionary)
- optional_bonuses.StripVisitor - **INHERITS** -> optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.StripVisitor - **DECLARES_METHOD** -> optional_bonuses.StripVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.StripVisitor - **DECLARES_METHOD** -> optional_bonuses.StripVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.StripVisitor - **DECLARES_METHOD** -> optional_bonuses.StripVisitor.ValuesMerger (Runtime class dictionary)
- optional_bonuses.StripVisitor - **DECLARES_METHOD** -> optional_bonuses.StripVisitor._StripVisitor__getShownProbability (Runtime class dictionary)
- optional_bonuses.StripVisitor - **DECLARES_METHOD** -> optional_bonuses.StripVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses - **IMPORTS** -> typing (Runtime module namespace reference)
- optional_bonuses.NodeVisitor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.walkBonuses (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor._walkSubsection (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.onMergeValue (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.beforeWalk (Runtime class dictionary)
- optional_bonuses.NodeVisitor - **DECLARES_METHOD** -> optional_bonuses.NodeVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses.BonusItemsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- optional_bonuses.BonusItemsCache - **DECLARES_METHOD** -> optional_bonuses.BonusItemsCache.isItemExists (Runtime class dictionary)
- optional_bonuses.BonusItemsCache - **DECLARES_METHOD** -> optional_bonuses.BonusItemsCache.isInventoryChanged (Runtime class dictionary)
- optional_bonuses.BonusItemsCache - **DECLARES_METHOD** -> optional_bonuses.BonusItemsCache.getRawData (Runtime class dictionary)
- optional_bonuses.BonusItemsCache - **DECLARES_METHOD** -> optional_bonuses.BonusItemsCache.getFinalizedCache (Runtime class dictionary)
- optional_bonuses.BonusItemsCache - **DECLARES_METHOD** -> optional_bonuses.BonusItemsCache.onItemAccepted (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **INHERITS** -> optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor.beforeWalk (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor._ProbabilityVisitor__trackChoice (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor.getBonusTrack (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor - **DECLARES_METHOD** -> optional_bonuses.ProbabilityVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses - **IMPORTS** -> copy (Runtime module namespace reference)
- optional_bonuses.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- optional_bonuses - **IMPORTS** -> time (Runtime module namespace reference)