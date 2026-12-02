# fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component
- **Objects:** 71
- **Updated:** 2026-12-02 10:59:40

## Objects

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/base/fun_vehicles_filter_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FUN_RANDOM_CRITERIA", 
    "FunRandomVehiclesFilterComponent", 
    "FunSubModesWatcher", 
    "REQ_CRITERIA", 
    "VehiclesFilterComponent", 
    "absolute_import", 
    "hasDesiredSubMode", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FUN_RANDOM_CRITERIA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomVehiclesFilterComponent__createCriteria", 
    "_FunRandomVehiclesFilterComponent__getSubModeCriteria", 
    "_FunRandomVehiclesFilterComponent__onSubModeChanged", 
    "destroy", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA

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

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicle Customization, Equipment and Consumables

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._setCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.criteria (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.VehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **INHERITS** -> gui.impl.lobby.hangar.base.vehicles_filter_component.VehiclesFilterComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__onSubModeChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__getSubModeCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.destroy (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent.initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.FunRandomVehiclesFilterComponent._FunRandomVehiclesFilterComponent__createCriteria (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NONE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.SHELL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.SECRET (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BADGE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ALL (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.base.fun_vehicles_filter_component.REQ_CRITERIA.BOOSTER (Runtime class dictionary)