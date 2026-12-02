# messenger.formatters.auto_boxes_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.auto_boxes_subformatters
- **Objects:** 85
- **Updated:** 2026-12-02 11:21:45

## Objects

### messenger.formatters.auto_boxes_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/auto_boxes_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ALL_LUNAR_NY_LOOT_BOX_TYPES", 
    "AsyncAutoLootBoxSubFormatter", 
    "AutoLootBoxSubFormatter", 
    "BADGES_BLOCK", 
    "BigWorld", 
    "DEFAULT_EVENT_NAME", 
    "EventBoxesFormatter", 
    "IAutoLootBoxSubFormatter", 
    "IItemsCache", 
    "LootBoxAchievesFormatter", 
    "LootBoxSystemAutoOpenFormatter", 
    "LunarNYEnvelopeAutoOpenFormatter", 
    "MessageData", 
    "NotificationPathPart", 
    "NotificationPriorityLevel", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "SyncAutoLootBoxSubFormatter", 
    "TEXT_RESOURCE_PREFIX", 
    "WTLootBoxes", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getAchievementFactory", 
    "getCustomizationItemData", 
    "getMergedBonusesFromDicts", 
    "getRewardsForBoxes", 
    "getTextResource", 
    "preformatRewardsInfo", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_AutoLootBoxSubFormatter__itemsCache", 
    "_isBoxOfRequiredTypes", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter._isBoxOfRequiredTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boxID, boxTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter.getBoxesOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.DEFAULT_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootbox_system

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBoxesFormatter__getFormattedBoxes", 
    "_EventBoxesFormatter__itemsCache", 
    "_getMessageTemplate", 
    "_getTextResPath", 
    "_isBoxOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._EventBoxesFormatter__getFormattedBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, openedBoxesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getMessageTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getTextResPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter"
}

**Additional Topics:** Events and Handlers, File System and Packages, Localization and Text, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._isBoxOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isBoxOfRequiredTypes", 
    "_isBoxOfThisGroup", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfRequiredTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boxID, boxTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter.getBoxesOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication, Vehicles

### messenger.formatters.auto_boxes_subformatters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LootBoxSystemAutoOpenFormatter__BREAK", 
    "_LootBoxSystemAutoOpenFormatter__MESSAGE_TEMPLATE", 
    "_LootBoxSystemAutoOpenFormatter__getEventNames", 
    "_LootBoxSystemAutoOpenFormatter__getMessage", 
    "format", 
    "getBoxesOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getEventNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, openedBoxes, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.getBoxesOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DECAL_TYPE_NAME", 
    "_LunarNYEnvelopeAutoOpenFormatter__MESSAGE_TEMPLATE", 
    "_LunarNYEnvelopeAutoOpenFormatter__extractAchievements", 
    "_LunarNYEnvelopeAutoOpenFormatter__makeAchieve", 
    "_LunarNYEnvelopeAutoOpenFormatter__makeDecalsString", 
    "_isBoxOfThisGroup", 
    "format", 
    "formatAchieves"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeDecalsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customizations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Vehicle Customization, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._isBoxOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.formatAchieves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rewards, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.auto_boxes_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.auto_boxes_subformatters.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.auto_boxes_subformatters.NotificationPathPart

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "COUNT", 
    "HEADER", 
    "MAIN", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.formatters.auto_boxes_subformatters.NotificationPathPart._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.NotificationPathPart"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel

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

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.R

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

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.TEXT_RESOURCE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootbox_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Localization and Text, Resources and Configuration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WTLootBoxes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "WT_BOSS", 
    "WT_HUNTER", 
    "WT_SPECIAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._waitForSyncItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.getCustomizationItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.getRewardsForBoxes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, boxIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Resources and Configuration, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.preformatRewardsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.auto_boxes_subformatters.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.SyncAutoLootBoxSubFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getEventNames (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxSystemAutoOpenFormatter._LootBoxSystemAutoOpenFormatter__getMessage (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.NotificationPathPart - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPathPart - **INHERITS** -> enum.Enum (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPathPart - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.NotificationPathPart._member_type_ (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters.WTLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.formatAchieves (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeDecalsString (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LunarNYEnvelopeAutoOpenFormatter._LunarNYEnvelopeAutoOpenFormatter__makeAchieve (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfRequiredTypes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.IAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter._isBoxOfRequiredTypes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter.getBoxesOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.auto_boxes_subformatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.auto_boxes_subformatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **INHERITS** -> messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getTextResPath (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._getMessageTemplate (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter.format (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._EventBoxesFormatter__getFormattedBoxes (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter - **DECLARES_METHOD** -> messenger.formatters.auto_boxes_subformatters.EventBoxesFormatter._isBoxOfThisGroup (Runtime class dictionary)
- messenger.formatters.auto_boxes_subformatters - **IMPORTS** -> BigWorld (Runtime module namespace reference)