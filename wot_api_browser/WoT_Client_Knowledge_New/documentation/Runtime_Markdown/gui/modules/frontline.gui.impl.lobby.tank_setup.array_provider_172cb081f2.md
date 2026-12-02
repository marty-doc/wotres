# frontline.gui.impl.lobby.tank_setup.array_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.tank_setup.array_provider
- **Objects:** 230
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.tank_setup.array_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/tank_setup/array_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseVehSectionContext", 
    "BattleAbility", 
    "BattleAbilityMixin", 
    "BattleAbilityProvider", 
    "BattleAbilitySlotModel", 
    "CATEGORIES_ORDER", 
    "GUI_ITEM_TYPE", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "NONE_ID", 
    "REQ_CRITERIA", 
    "Tapped", 
    "VehicleBaseArrayProvider", 
    "WeakMixin", 
    "absolute_import", 
    "dependency", 
    "searchRankForSlot", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext.slotID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BattleAbility__epicMetaGameCtrl", 
    "_getAltPrice", 
    "_level", 
    "_unlocked", 
    "fullDescription", 
    "getInstalledVehicles", 
    "getSubTypeName", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "itemTypeName", 
    "level", 
    "mayInstall", 
    "mayPurchase", 
    "setLevel", 
    "shortDescription", 
    "shortFilterAlert", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.getSubTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.shortFilterAlert

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "fromBattleAbility"
  ], 
  "bases": [
    "WeakMixin.WeakMixin", 
    "WeakMixin.Tapped"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin.fromBattleAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleAbilityProvider__epicMetaGameCtrl", 
    "_BattleAbilityProvider__sessionProvider", 
    "_fillStatus", 
    "_getCategoryRank", 
    "_getCriteria", 
    "_getEpicSkills", 
    "_getItemTypeID", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItemsList", 
    "updateArray", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getCategoryRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getAbilitiesByRank", 
    "getAbilitiesByRankType", 
    "getCategory", 
    "getCost", 
    "getDescription", 
    "getLevel", 
    "getRank", 
    "getRanks", 
    "getRanksType", 
    "getSkillId", 
    "getTargetSlotId", 
    "setAbilitiesByRank", 
    "setCategory", 
    "setCost", 
    "setDescription", 
    "setLevel", 
    "setRank", 
    "setRanks", 
    "setSkillId", 
    "setTargetSlotId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getAbilitiesByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getAbilitiesByRankType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRanksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getSkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getTargetSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setAbilitiesByRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setSkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setTargetSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Security and Validation

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Damage and Destruction, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Battle Logic, Visual Effects, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider"
}

**Additional Topics:** Vehicles, Ballistics and Shells, Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tank_setup.array_provider.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.Tapped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "tap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.Tapped.tap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *appliers, **props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.Tapped"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider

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

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillBuyPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillBuyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, isInstalledOrMounted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.getItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.getUnfilteredItemsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.hasUnfitItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### frontline.gui.impl.lobby.tank_setup.array_provider.WeakMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tank_setup.array_provider.searchRankForSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotIdx, slotEventsConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BaseVehSectionContext.slotID (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_slot_model.BaseSlotModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getAbilitiesByRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getAbilitiesByRankType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getTargetSlotId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRanksType (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getSkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setAbilitiesByRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setTargetSlotId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getCost (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setCost (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.getRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilitySlotModel.setSkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.tank_setup.array_provider.WeakMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin - **INHERITS** -> WeakMixin.WeakMixin (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin - **INHERITS** -> WeakMixin.Tapped (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityMixin.fromBattleAbility (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.BaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillBuyStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._isInstallAllowed (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillBuyPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getCurrentLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.hasUnfitItems (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._mayInstall (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getItemCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getInstalledLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider._getSetupLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.getUnfilteredItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.VehicleBaseArrayProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **INHERITS** -> gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.itemTypeName (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.getSubTypeName (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.mayInstall (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.setLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInOtherLayout (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility._getAltPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.userType (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.mayPurchase (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.shortDescription (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.level (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.fullDescription (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.shortFilterAlert (Runtime property descriptor)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInSetup (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbility.isInstalled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.Tapped - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.Tapped - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.Tapped.tap (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.getItemViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getCategoryRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.fillArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getItemTypeID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.updateArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tank_setup.array_provider.BattleAbilityProvider._getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.array_provider.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)