# advanced_achievements_client.getters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/advanced_achievements_client.getters
- **Objects:** 48
- **Updated:** 2026-12-02 10:57:17

## Objects

### advanced_achievements_client.getters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/advanced_achievements_client/getters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ALLOWED_ACHIEVEMENT_TYPES", 
    "AchievementType", 
    "BONUS_PRIORITY_MAP", 
    "BonusTuple", 
    "DogTagComponentBonus", 
    "NEAREST_REQUIRED_COUNT", 
    "ROOT_ACHIEVEMENT_IDS", 
    "_NearestCollector", 
    "_RewardManager", 
    "_iterateRootAchievements", 
    "absolute_import", 
    "getAchievementByID", 
    "getAchievementDependencies", 
    "getAchievementsEarnedBeforeTime", 
    "getAllDependenciesInTree", 
    "getBonusTuples", 
    "getCache", 
    "getLastReceivedAchievements", 
    "getNearest", 
    "getTotalProgress", 
    "getTotalScore", 
    "getTrophiesAchievements", 
    "items", 
    "namedtuple", 
    "range", 
    "sys", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.AchievementType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.AchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.AchievementType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BonusTuple(achievement, bonus)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "achievement", 
    "bonus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BonusTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BonusTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple.achievement

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.BonusTuple.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.BonusTuple"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.DogTagComponentBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DogTagComponentRecord", 
    "getDogTagComponents", 
    "getUnlockedComponents", 
    "makeComponentRecord"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### advanced_achievements_client.getters.DogTagComponentBonus._DogTagComponentRecord

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_DogTagComponentRecord(componentId, unlock, value, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### advanced_achievements_client.getters.DogTagComponentBonus.getDogTagComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### advanced_achievements_client.getters.DogTagComponentBonus.getUnlockedComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### advanced_achievements_client.getters.DogTagComponentBonus.makeComponentRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.DogTagComponentBonus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### advanced_achievements_client.getters.NEAREST_REQUIRED_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NearestCollector__DESIRED_COUNT_BY_TYPE", 
    "_NearestCollector__MATCHING_TYPES", 
    "_NearestCollector__collectAll", 
    "_NearestCollector__collectForTree", 
    "_NearestCollector__compareAchievementsKey", 
    "_NearestCollector__getIndexOfTopAchievement", 
    "_NearestCollector__getTopAchievementsForType", 
    "_NearestCollector__sortAchievements", 
    "extract"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__collectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__collectForTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootAchievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__compareAchievementsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__getIndexOfTopAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__getTopAchievementsForType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector._NearestCollector__sortAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._NearestCollector.extract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._NearestCollector"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters._RewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RewardManager__hideInvisibleBonusTuples", 
    "_RewardManager__isVisibleBonusTuple", 
    "_RewardManager__sortBonusTuples", 
    "composeBonusTuples"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.getters._RewardManager._RewardManager__hideInvisibleBonusTuples

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusTuples)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._RewardManager"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.getters._RewardManager._RewardManager__isVisibleBonusTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._RewardManager"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.getters._RewardManager._RewardManager__sortBonusTuples

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusTuples)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._RewardManager"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.getters._RewardManager.composeBonusTuples

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, achievements, hideInvisible, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters._RewardManager"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.getters._iterateRootAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getAchievementByID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getAchievementDependencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getAchievementsEarnedBeforeTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, requestedTimestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getAllDependenciesInTree

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getBonusTuples

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getLastReceivedAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getNearest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getTotalProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getTotalScore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.getTrophiesAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.getters.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.getters.range"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advanced_achievements_client.getters.AchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.getters.AchievementType - **DECLARES_METHOD** -> advanced_achievements_client.getters.AchievementType._member_type_ (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- advanced_achievements_client.getters.DogTagComponentBonus - **DECLARES_METHOD** -> advanced_achievements_client.getters.DogTagComponentBonus.getUnlockedComponents (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus - **DECLARES_METHOD** -> advanced_achievements_client.getters.DogTagComponentBonus.makeComponentRecord (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus - **DECLARES_METHOD** -> advanced_achievements_client.getters.DogTagComponentBonus.getDogTagComponents (Runtime class dictionary)
- advanced_achievements_client.getters.DogTagComponentBonus - **DECLARES_METHOD** -> advanced_achievements_client.getters.DogTagComponentBonus._DogTagComponentRecord (Runtime class dictionary)
- advanced_achievements_client.getters - **IMPORTS** -> sys (Runtime module namespace reference)
- advanced_achievements_client.getters._NearestCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__compareAchievementsKey (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__collectAll (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__collectForTree (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__getTopAchievementsForType (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__getIndexOfTopAchievement (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector._NearestCollector__sortAchievements (Runtime class dictionary)
- advanced_achievements_client.getters._NearestCollector - **DECLARES_METHOD** -> advanced_achievements_client.getters._NearestCollector.extract (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advanced_achievements_client.getters.BonusTuple - **DECLARES_METHOD** -> advanced_achievements_client.getters.BonusTuple._replace (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple - **DECLARES_PROPERTY** -> advanced_achievements_client.getters.BonusTuple.bonus (Runtime property descriptor)
- advanced_achievements_client.getters.BonusTuple - **DECLARES_METHOD** -> advanced_achievements_client.getters.BonusTuple._make (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple - **DECLARES_METHOD** -> advanced_achievements_client.getters.BonusTuple._asdict (Runtime class dictionary)
- advanced_achievements_client.getters.BonusTuple - **DECLARES_PROPERTY** -> advanced_achievements_client.getters.BonusTuple.achievement (Runtime property descriptor)
- advanced_achievements_client.getters - **IMPORTS** -> advanced_achievements_client.items (Runtime module namespace reference)
- advanced_achievements_client.getters._RewardManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.getters._RewardManager - **DECLARES_METHOD** -> advanced_achievements_client.getters._RewardManager.composeBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager - **DECLARES_METHOD** -> advanced_achievements_client.getters._RewardManager._RewardManager__sortBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager - **DECLARES_METHOD** -> advanced_achievements_client.getters._RewardManager._RewardManager__hideInvisibleBonusTuples (Runtime class dictionary)
- advanced_achievements_client.getters._RewardManager - **DECLARES_METHOD** -> advanced_achievements_client.getters._RewardManager._RewardManager__isVisibleBonusTuple (Runtime class dictionary)
- advanced_achievements_client.getters.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- advanced_achievements_client.getters.range - **DECLARES_METHOD** -> advanced_achievements_client.getters.range.count (Runtime class dictionary)
- advanced_achievements_client.getters.range - **DECLARES_METHOD** -> advanced_achievements_client.getters.range.index (Runtime class dictionary)
- advanced_achievements_client.getters.range - **DECLARES_PROPERTY** -> advanced_achievements_client.getters.range.stop (Runtime property descriptor)
- advanced_achievements_client.getters.range - **DECLARES_PROPERTY** -> advanced_achievements_client.getters.range.start (Runtime property descriptor)
- advanced_achievements_client.getters.range - **DECLARES_PROPERTY** -> advanced_achievements_client.getters.range.step (Runtime property descriptor)
- advanced_achievements_client.getters.range - **DECLARES_METHOD** -> advanced_achievements_client.getters.range._newrange__getitem_slice (Runtime class dictionary)
- advanced_achievements_client.getters - **IMPORTS** -> typing (Runtime module namespace reference)