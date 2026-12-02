# gui.shared.gui_items.dossier.achievements.simple_progress_achvs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.simple_progress_achvs
- **Objects:** 114
- **Updated:** 2026-12-02 11:16:43

## Objects

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/simple_progress_achvs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BeasthunterAchievement", 
    "BruteForceAchievement", 
    "Collector20Achievement", 
    "CrucialShotAchievement", 
    "Deprecated", 
    "FightingReconnaissanceAchievement", 
    "FireAndSteelAchievement", 
    "GeniusForWarAchievement", 
    "GuerrillaAchievement", 
    "HasVehiclesList", 
    "HeavyFireAchievement", 
    "IItemsCache", 
    "InfiltratorAchievement", 
    "MousebaneAchievement", 
    "PattonValleyAchievement", 
    "PrematureDetonationAchievement", 
    "PromisingFighterAchievement", 
    "PyromaniacAchievement", 
    "REQ_CRITERIA", 
    "RangerAchievement", 
    "ReliableComradeAchievement", 
    "SentinelAchievement", 
    "SimpleProgressAchievement", 
    "SinaiAchievement", 
    "TankwomenAchievement", 
    "WolfAmongSheepAchievement", 
    "_AB", 
    "absolute_import", 
    "dependency", 
    "getCollector20Config", 
    "getCollector20Requirements", 
    "getDossiersCache"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Collector20Achievement__itemsCache", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_sortKey"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._sortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.VehicleData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleData(name, nation, level, type, icon, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._sortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.hasVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Controls and Input, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement"
}

**Additional Topics:** User Interface, Controls and Input, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement.getNextLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement"
}

**Additional Topics:** User Interface, Controls and Input, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.isInNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs._AB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getCollector20Config

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getCollector20Requirements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getDossiersCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.VehicleData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement.getNextLevelInfo (Runtime class dictionary)