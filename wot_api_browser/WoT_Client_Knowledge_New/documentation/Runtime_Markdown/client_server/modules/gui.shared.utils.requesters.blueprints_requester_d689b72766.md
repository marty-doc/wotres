# gui.shared.utils.requesters.blueprints_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.blueprints_requester
- **Objects:** 154
- **Updated:** 2026-12-02 11:17:31

## Objects

### gui.shared.utils.requesters.blueprints_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/blueprints_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "BlueprintTypes", 
    "BlueprintsRequester", 
    "IBlueprintsRequester", 
    "IItemsCache", 
    "ILobbyContext", 
    "IntelligenceDataFragment", 
    "Layout", 
    "NationalBlueprintFragment", 
    "OrderedDict", 
    "SPECIAL_BLUEPRINT_LEVEL", 
    "_BlueprintData", 
    "_DEFAULT_LAYOUT", 
    "_isUnsuitableForBlueprints", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "dependency", 
    "division", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getNationalFragmentCD", 
    "getUniqueBlueprints", 
    "getVehicleCD", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "iteritems", 
    "logging", 
    "makeIntelligenceCD", 
    "makeNationalCD", 
    "namedtuple", 
    "nations", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int", 
    "toIntFragmentCD", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BlueprintsRequester__bpfDecoder", 
    "_BlueprintsRequester__createLayoutData", 
    "_BlueprintsRequester__getAllyConversionCoefs", 
    "_BlueprintsRequester__itemsCache", 
    "_BlueprintsRequester__lobbyContext", 
    "_bpfConfig", 
    "_preprocessValidData", 
    "_requestCache", 
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "clear", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBlueprintsRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__bpfDecoder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blueprintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__createLayoutData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel, hasBlueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._bpfConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.calculateCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCost, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.canConvertToVehicleFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getAllNationalFragmentsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getConvertibleFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getFragmentDiscountAndCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel, xpFullCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getIntelligenceCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalAllianceFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalRequiredOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredCountAndDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredIntelligenceAndNational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasBlueprintsOrFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasUniversalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isBlueprintsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isLastFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalCount, filledCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.calculateCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCost, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.canConvertToVehicleFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getAllNationalFragmentsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getConvertibleFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getFragmentDiscountAndCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel, xpFullCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getIntelligenceCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalAllianceFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalRequiredOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredCountAndDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredIntelligenceAndNational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasBlueprintsOrFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasUniversalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isBlueprintsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isLastFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalCount, filledCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "isUniversal", 
    "nationID"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.isUniversal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "LAYOUTS", 
    "_Layout__checkParams", 
    "_Layout__numberOfSetBits", 
    "asInt", 
    "calcEmptyfromInt", 
    "calcFilledfromInt", 
    "columns", 
    "emptyCount", 
    "filledCount", 
    "fromInt", 
    "layoutData", 
    "rows", 
    "stamps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout._Layout__checkParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout._Layout__numberOfSetBits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.asInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.calcEmptyfromInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.calcFilledfromInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.emptyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.filledCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.Layout.fromInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.Layout"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FTYPE", 
    "fromNation", 
    "isUniversal"
  ], 
  "bases": [
    "blueprints.FragmentTypes.BlueprintFragment"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.fromNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.isUniversal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BlueprintData(filledCount, totalCount, canConvert)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canConvert", 
    "filledCount", 
    "totalCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BlueprintData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BlueprintData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.canConvert

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.filledCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._BlueprintData.totalCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.blueprints_requester._BlueprintData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._isUnsuitableForBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.defaultdict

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.blueprints_requester.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.getFragmentNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.getNationalFragmentCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.getUniqueBlueprints

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.getVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.getVehicleCDForIntelligence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.getVehicleCDForNational

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.blueprints_requester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.makeIntelligenceCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.makeNationalCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.toIntFragmentCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.blueprints_requester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.blueprints_requester.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.defaultdict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.defaultdict.copy (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBlueprintsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._bpfConfig (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__bpfDecoder (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester._BlueprintsRequester__createLayoutData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.BlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.keys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.pop (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.copy (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.items (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.values (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.OrderedDict - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment - **INHERITS** -> blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.isUniversal (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.IntelligenceDataFragment.nationID (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IBlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment - **INHERITS** -> blueprints.FragmentTypes.BlueprintFragment (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.isUniversal (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.NationalBlueprintFragment.fromNation (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData.filledCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData.canConvert (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData._make (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData.totalCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester._BlueprintData - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester._BlueprintData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.blueprints_requester - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.shared.utils.requesters.blueprints_requester.Layout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.Layout.filledCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout._Layout__numberOfSetBits (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout.fromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout.calcFilledfromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout._Layout__checkParams (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout.calcEmptyfromInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.blueprints_requester.Layout.emptyCount (Runtime property descriptor)
- gui.shared.utils.requesters.blueprints_requester.Layout - **DECLARES_METHOD** -> gui.shared.utils.requesters.blueprints_requester.Layout.asInt (Runtime class dictionary)
- gui.shared.utils.requesters.blueprints_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)