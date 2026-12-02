# gui.impl.lobby.marathon.marathon_reward_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.marathon.marathon_reward_helper
- **Objects:** 43
- **Updated:** 2026-12-02 11:12:37

## Objects

### gui.impl.lobby.marathon.marathon_reward_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IGuiLoader", 
    "IItemsCache", 
    "R", 
    "SpecialRewardData", 
    "Vehicle", 
    "dependency", 
    "formatEliteVehicle", 
    "getRewardImage", 
    "getRewardLabel", 
    "getRewardOverlayType", 
    "getVehicleStrID", 
    "int2roman", 
    "loadedViewPredicate", 
    "namedtuple", 
    "re", 
    "showMarathonReward"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Platform and System Integration, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache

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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SpecialRewardData(sourceName, congratsSourceId, vehicleName, vehicleLvl, vehicleIsElite, vehicleType, goToVehicleBtn, videoShownKey)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "congratsSourceId", 
    "goToVehicleBtn", 
    "sourceName", 
    "vehicleIsElite", 
    "vehicleLvl", 
    "vehicleName", 
    "vehicleType", 
    "videoShownKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SpecialRewardData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SpecialRewardData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.congratsSourceId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.goToVehicleBtn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.sourceName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleIsElite

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleLvl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.videoShownKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.formatEliteVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isElite, typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardOverlayType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (overlayType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.getVehicleStrID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.marathon.marathon_reward_helper.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.loadedViewPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.marathon.marathon_reward_helper.showMarathonReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD, videoShownKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.marathon.marathon_reward_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper - **IMPORTS** -> re (Runtime module namespace reference)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleLvl (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._make (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleIsElite (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._replace (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_METHOD** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._asdict (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.goToVehicleBtn (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleType (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.videoShownKey (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.sourceName (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleName (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData - **DECLARES_PROPERTY** -> gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.congratsSourceId (Runtime property descriptor)