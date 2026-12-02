# gui.impl.lobby.tank_setup.array_providers.battle_booster

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.array_providers.battle_booster
- **Objects:** 131
- **Updated:** 2026-12-02 11:13:23

## Objects

### gui.impl.lobby.tank_setup.array_providers.battle_booster

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/array_providers/battle_booster.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseBattleBoosterProvider", 
    "BaseSlotModel", 
    "BattleBoosterSlotModel", 
    "CrewBattleBoosterProvider", 
    "GUI_ITEM_TYPE", 
    "ItemHighlightTypes", 
    "OptDeviceBattleBoosterProvider", 
    "REQ_CRITERIA", 
    "VehicleBaseArrayProvider", 
    "formatValueToColorTag", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_fillStatus", 
    "_getEquipment", 
    "_getInstaledBoosterSet", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getInstaledBoosterSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_initialize", 
    "getHighlightType", 
    "getImageName", 
    "getInstalledSlotId", 
    "getIntCD", 
    "getIsDisabled", 
    "getIsFreeToDemount", 
    "getIsLocked", 
    "getIsMounted", 
    "getIsMountedInOtherSetup", 
    "getIsMountedMoreThanOne", 
    "getIsVisible", 
    "getItemInstalledSetupIdx", 
    "getItemInstalledSetupSlotIdx", 
    "getItemTypeID", 
    "getItemsInStorage", 
    "getItemsInVehicle", 
    "getLockReason", 
    "getName", 
    "getOverlayType", 
    "getPriceType", 
    "getSpecializationsType", 
    "price", 
    "setHighlightType", 
    "setImageName", 
    "setInstalledSlotId", 
    "setIntCD", 
    "setIsDisabled", 
    "setIsFreeToDemount", 
    "setIsLocked", 
    "setIsMounted", 
    "setIsMountedInOtherSetup", 
    "setIsMountedMoreThanOne", 
    "setIsVisible", 
    "setItemInstalledSetupIdx", 
    "setItemInstalledSetupSlotIdx", 
    "setItemTypeID", 
    "setItemsInStorage", 
    "setItemsInVehicle", 
    "setLockReason", 
    "setName", 
    "setOverlayType", 
    "specializations"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getInstalledSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedInOtherSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getSpecializationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setInstalledSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedInOtherSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.specializations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIsBuyMoreDisabled", 
    "getIsBuyMoreVisible", 
    "setDescription", 
    "setIsBuyMoreDisabled", 
    "setIsBuyMoreVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillDescription", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA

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

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleBaseArrayProvider__hasUnfitItems", 
    "_fillBuyPrice", 
    "_fillBuyStatus", 
    "_fillStatus", 
    "_getCriteria", 
    "_getCurrentLayout", 
    "_getInstalledLayout", 
    "_getItemCriteria", 
    "_getSetupLayout", 
    "_getVehicle", 
    "_interactor", 
    "_isInstallAllowed", 
    "_mayInstall", 
    "createSlot", 
    "getItemsList", 
    "getUnfilteredItemsList", 
    "hasUnfitItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, isInstalledOrMounted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getUnfilteredItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.array_providers.battle_booster.formatValueToColorTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.array_providers.battle_booster.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

## Relationships

- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.OptDeviceBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.CrewBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getEquipment (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getInstaledBoosterSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setLockReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMounted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupSlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getSpecializationsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.price (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMounted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setImageName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsMountedInOtherSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIsMountedInOtherSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getItemsInStorage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getLockReason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemTypeID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setInstalledSlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setItemInstalledSetupSlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.specializations (Runtime property descriptor)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getInstalledSlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.getImageName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseSlotModel.setIsFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.getIsBuyMoreVisible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BattleBoosterSlotModel.setIsBuyMoreDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.array_providers.battle_booster - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)