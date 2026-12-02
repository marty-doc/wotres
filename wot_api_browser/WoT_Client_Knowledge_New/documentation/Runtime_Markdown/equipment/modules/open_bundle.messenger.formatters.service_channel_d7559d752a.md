# open_bundle.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.messenger.formatters.service_channel
- **Objects:** 20
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "OpenBundleAchievesFormatter", 
    "QuestAchievesFormatter", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "getRecruitInfo", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_processTankmanToken", 
    "_processTokens", 
    "formatData", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTankmanToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenName, tokenData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication, Store and Purchases, Vehicles

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter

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

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### open_bundle.messenger.formatters.service_channel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatData (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTankmanToken (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.OpenBundleAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter - **DECLARES_METHOD** -> open_bundle.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- open_bundle.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)