# gui.shared.gui_items.dossier.achievements.nation_specific_achvs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.nation_specific_achvs
- **Objects:** 48
- **Updated:** 2026-12-02 11:16:41

## Objects

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/nation_specific_achvs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CollectorVehicleConsts", 
    "HasVehiclesList", 
    "IItemsCache", 
    "MechEngineerAchievement", 
    "NationSpecificAchievement", 
    "TankExpertAchievement", 
    "VehicleCollectorAchievement", 
    "absolute_import", 
    "dependency", 
    "getAllCollectorVehicles", 
    "getMechanicEngineerRequirements", 
    "getTankExpertRequirements", 
    "getVehicleCollectorRequirements"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.CollectorVehicleConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList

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

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.VehicleData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleData(name, nation, level, type, icon, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._sortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.hasVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache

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

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LIST_NAME", 
    "_MEDAL_NAME", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._parseVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, nationID, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_LIST_NAME", 
    "_NATIONAL_VEHICLES", 
    "_compare", 
    "_getAllSuitableVehicles", 
    "_getDoneStatus", 
    "_nationID", 
    "_readLevelUpTotalValue", 
    "_readValue", 
    "getNationID", 
    "getVehiclesListTitle", 
    "makeFullName"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getAllSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.makeFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._parseVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_LIST_NAME", 
    "_MEDAL_NAME", 
    "_NATIONAL_VEHICLES", 
    "_VehicleCollectorAchievement__getInventoryCollectibleVehicles", 
    "_VehicleCollectorAchievement__hasCollectibleVehicles", 
    "_VehicleCollectorAchievement__itemsCache", 
    "_getAllSuitableVehicles", 
    "_getVehiclesDescrsList", 
    "_parseVehiclesDescrsList", 
    "_readLevelUpValue", 
    "isActive", 
    "isHidden"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._VehicleCollectorAchievement__getInventoryCollectibleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getAllSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._parseVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getAllCollectorVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID=-1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getMechanicEngineerRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getTankExpertRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.nation_specific_achvs.getVehicleCollectorRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

## Relationships

- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.TankExpertAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.VehicleCollectorAchievement._VehicleCollectorAchievement__getInventoryCollectibleVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.MechEngineerAchievement._parseVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.makeFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.NationSpecificAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.VehicleData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.nation_specific_achvs.IItemsCache.onDisconnected (Runtime class dictionary)