# gui.battle_control.gui_vehicle_builder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.gui_vehicle_builder
- **Objects:** 79
- **Updated:** 2026-12-02 11:04:19

## Objects

### gui.battle_control.gui_vehicle_builder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/gui_vehicle_builder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "IGuiItemsFactory", 
    "VehicleBuilder", 
    "VehicleState", 
    "absolute_import", 
    "dependency", 
    "getInstalledShells", 
    "setDisabledSwitches", 
    "setFeatures", 
    "unpackActionCDs", 
    "updateInvInstalled", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.EXT_DATA_MODIFIERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleModifiers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.battle_control.gui_vehicle_builder.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles, Vehicle Physics and Movement

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__assertNotSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (target, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__updateInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setAmmunitionSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehSetups, setupIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setPostProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setRoleSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD, vehSetups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setStrCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.getInstalledShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellsCDs, shellsLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.setDisabledSwitches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, groupIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.setFeatures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, actionCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.unpackActionCDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionCDs, vppCache, treeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.battle_control.gui_vehicle_builder.updateInvInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invData, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

## Relationships

- gui.battle_control.gui_vehicle_builder - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.gui_vehicle_builder - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.gui_vehicle_builder.VehicleState.features (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.addFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.getDefaultState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.removePair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.toActionCDs (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.removeUnlock (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.isEmpty (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.hasFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.setPair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.isUnlocked (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.toRawData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.addUnlock (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.gui_vehicle_builder.VehicleState.unlocks (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.getPair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.gui_vehicle_builder.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_PROPERTY** -> gui.battle_control.gui_vehicle_builder.VehicleState.pairs (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.removeFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState.clean (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState - **DECLARES_METHOD** -> gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)