# advanced_achievements_client.items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/advanced_achievements_client.items
- **Objects:** 74
- **Updated:** 2026-12-02 10:57:18

## Objects

### advanced_achievements_client.items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/advanced_achievements_client/items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AchievementType", 
    "CumulativeAchievement", 
    "IItemsCache", 
    "IconPositions", 
    "IconSizeMap", 
    "RegularAchievement", 
    "SoftException", 
    "SteppedAchievement", 
    "UIConfigFields", 
    "VirtualStepAchievement", 
    "_BaseGuiAchievement", 
    "_Progress", 
    "_Rewards", 
    "absolute_import", 
    "createAchievement", 
    "division", 
    "getCache", 
    "getNonQuestBonuses", 
    "replace_none_kwargs", 
    "splitAdvancedAchievementsBonuses", 
    "sys", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.AchievementType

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

### advanced_achievements_client.items.AchievementType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.AchievementType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.CumulativeAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CumulativeAchievement__getChildIDs", 
    "_TYPE", 
    "getChildsIterator", 
    "getProgress", 
    "getScore"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.CumulativeAchievement._CumulativeAchievement__getChildIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.CumulativeAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.CumulativeAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.CumulativeAchievement.getScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### advanced_achievements_client.items.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IconPositions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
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

### advanced_achievements_client.items.IconPositions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IconPositions"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.IconSizeMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL_MISSIONS", 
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

### advanced_achievements_client.items.IconSizeMap._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.IconSizeMap"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.RegularAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getConditionID", 
    "getProgress"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.RegularAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.RegularAchievement.getConditionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.RegularAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### advanced_achievements_client.items.SteppedAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getFakeAchievementForStage"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.SteppedAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.SteppedAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.UIConfigFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BACKGROUND", 
    "ICON_POSITION", 
    "ICON_SIZE_MAP", 
    "ORDER", 
    "STRING_KEY", 
    "THEME", 
    "TYPE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### advanced_achievements_client.items.UIConfigFields._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.UIConfigFields"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### advanced_achievements_client.items.VirtualStepAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TYPE", 
    "_VirtualStepAchievement__realProgress", 
    "_VirtualStepAchievement__stepData", 
    "getFakeAchievementForStage", 
    "getNextOrLastStageID", 
    "getOwnScore", 
    "getProgress", 
    "getRewards"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.VirtualStepAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.VirtualStepAchievement.getNextOrLastStageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.VirtualStepAchievement.getOwnScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.VirtualStepAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.VirtualStepAchievement.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.items._BaseGuiAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_BaseGuiAchievement__dossierDescr", 
    "_FieldNames", 
    "_OWN_SCORE", 
    "_TYPE", 
    "_getDossier", 
    "_getOrder", 
    "_staticData", 
    "getBackground", 
    "getCategory", 
    "getChildsIterator", 
    "getCurrentStageID", 
    "getDisplayType", 
    "getFakeAchievementForStage", 
    "getID", 
    "getIconPosition", 
    "getIconSizeMap", 
    "getInheritorsIterator", 
    "getNextOrLastStageID", 
    "getOpenByUnlock", 
    "getOwnScore", 
    "getProgress", 
    "getRewards", 
    "getScore", 
    "getStringKey", 
    "getTheme", 
    "getTimeStamp", 
    "getType", 
    "getVehicle", 
    "isDeprecated", 
    "makeAchievement"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement._FieldNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement._getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getCurrentStageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getIconPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getIconSizeMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getInheritorsIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getNextOrLastStageID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getOpenByUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getOwnScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.items._BaseGuiAchievement.getScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getStringKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getTheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getTimeStamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### advanced_achievements_client.items._BaseGuiAchievement.isDeprecated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._BaseGuiAchievement.makeAchievement

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._Progress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "current", 
    "getAsPercent", 
    "isCompleted", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._Progress.getAsPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._Progress"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._Progress.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._Progress"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items._Rewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Rewards__bonuses", 
    "_Rewards__points", 
    "getBonuses", 
    "getPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.items._Rewards.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._Rewards"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.items._Rewards.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advanced_achievements_client.items._Rewards"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advanced_achievements_client.items.createAchievement

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### advanced_achievements_client.items.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advanced_achievements_client.items.splitAdvancedAchievementsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advanced_achievements_client.items.AchievementType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.AchievementType - **DECLARES_METHOD** -> advanced_achievements_client.items.AchievementType._member_type_ (Runtime class dictionary)
- advanced_achievements_client.items.IconSizeMap - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.IconSizeMap - **DECLARES_METHOD** -> advanced_achievements_client.items.IconSizeMap._member_type_ (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement - **INHERITS** -> advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- advanced_achievements_client.items.VirtualStepAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.VirtualStepAchievement.getRewards (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.VirtualStepAchievement.getNextOrLastStageID (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.VirtualStepAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.VirtualStepAchievement.getOwnScore (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.VirtualStepAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement - **INHERITS** -> advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- advanced_achievements_client.items.CumulativeAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.CumulativeAchievement._CumulativeAchievement__getChildIDs (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.CumulativeAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.CumulativeAchievement.getScore (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.CumulativeAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items - **IMPORTS** -> sys (Runtime module namespace reference)
- advanced_achievements_client.items.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advanced_achievements_client.items.IItemsCache - **DECLARES_PROPERTY** -> advanced_achievements_client.items.IItemsCache.waitForSync (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache - **DECLARES_PROPERTY** -> advanced_achievements_client.items.IItemsCache.items (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache - **DECLARES_PROPERTY** -> advanced_achievements_client.items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache - **DECLARES_METHOD** -> advanced_achievements_client.items.IItemsCache.update (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache - **DECLARES_METHOD** -> advanced_achievements_client.items.IItemsCache.fini (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache - **DECLARES_METHOD** -> advanced_achievements_client.items.IItemsCache.init (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache - **DECLARES_METHOD** -> advanced_achievements_client.items.IItemsCache.onDisconnected (Runtime class dictionary)
- advanced_achievements_client.items.IconPositions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.IconPositions - **DECLARES_METHOD** -> advanced_achievements_client.items.IconPositions._member_type_ (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement - **INHERITS** -> advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- advanced_achievements_client.items.RegularAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.RegularAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.RegularAchievement.getConditionID (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.RegularAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- advanced_achievements_client.items._Progress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._Progress - **DECLARES_METHOD** -> advanced_achievements_client.items._Progress.isCompleted (Runtime class dictionary)
- advanced_achievements_client.items._Progress - **DECLARES_METHOD** -> advanced_achievements_client.items._Progress.getAsPercent (Runtime class dictionary)
- advanced_achievements_client.items.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._Rewards - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._Rewards - **DECLARES_METHOD** -> advanced_achievements_client.items._Rewards.getPoints (Runtime class dictionary)
- advanced_achievements_client.items._Rewards - **DECLARES_METHOD** -> advanced_achievements_client.items._Rewards.getBonuses (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getTheme (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getScore (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getType (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getID (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getTimeStamp (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement._getOrder (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.makeAchievement (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getBackground (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getVehicle (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getDisplayType (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getInheritorsIterator (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement._getDossier (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getOpenByUnlock (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getIconSizeMap (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getRewards (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_PROPERTY** -> advanced_achievements_client.items._BaseGuiAchievement.isDeprecated (Runtime property descriptor)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getIconPosition (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getCategory (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getStringKey (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getNextOrLastStageID (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement._FieldNames (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getOwnScore (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items._BaseGuiAchievement.getCurrentStageID (Runtime class dictionary)
- advanced_achievements_client.items - **IMPORTS** -> typing (Runtime module namespace reference)
- advanced_achievements_client.items.SteppedAchievement - **INHERITS** -> advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- advanced_achievements_client.items.SteppedAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.SteppedAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items.SteppedAchievement - **DECLARES_METHOD** -> advanced_achievements_client.items.SteppedAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items.UIConfigFields - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.UIConfigFields - **DECLARES_METHOD** -> advanced_achievements_client.items.UIConfigFields._member_type_ (Runtime class dictionary)