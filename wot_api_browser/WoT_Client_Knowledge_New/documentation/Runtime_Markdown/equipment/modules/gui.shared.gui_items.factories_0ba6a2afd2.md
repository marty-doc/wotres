# gui.shared.gui_items.factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.factories
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:45

## Objects

### gui.shared.gui_items.factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "AccountDossier", 
    "Attachment", 
    "BattleAbility", 
    "BattleBooster", 
    "Camouflage", 
    "ChassisMechanicItem", 
    "CrewBook", 
    "CrewSkin", 
    "Customization", 
    "CustomizationType", 
    "Decal", 
    "DecalType", 
    "EQUIPMENT_TYPES", 
    "Emblem", 
    "EngineMechanicItem", 
    "Equipment", 
    "GUI_ITEM_TYPE", 
    "GuiItemFactory", 
    "GunMechanicItem", 
    "IGuiItemsFactory", 
    "Inscription", 
    "Insignia", 
    "LOG_WARNING", 
    "LootBox", 
    "Modification", 
    "ModuleMechanicItem", 
    "OptionalDevice", 
    "Outfit", 
    "Paint", 
    "PersonalNumber", 
    "PostProgressionItem", 
    "ProjectionDecal", 
    "Sequence", 
    "Shell", 
    "ShellMechanicItem", 
    "StatTracker", 
    "Style", 
    "Tankman", 
    "TankmanDossier", 
    "Vehicle", 
    "VehicleChassis", 
    "VehicleDossier", 
    "VehicleEngine", 
    "VehicleFuelTank", 
    "VehicleGun", 
    "VehicleMechanicItem", 
    "VehicleRadio", 
    "VehicleTurret", 
    "_CUSTOMIZATION_TYPE_TO_CLS", 
    "_DECAL_TYPE_TO_CLS", 
    "_ITEM_TYPES_MAPPING", 
    "_NONE_GUI_ITEM_TYPE", 
    "_logger", 
    "absolute_import", 
    "badges", 
    "getTypeOfCompactDescr", 
    "logging", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "applyType", 
    "attachmentLogic", 
    "crashModelName", 
    "getIconApplied", 
    "hangarModelName", 
    "hasSlot", 
    "leftModelName", 
    "mayInstall", 
    "modelName", 
    "previewTexture", 
    "rightModelName", 
    "rotatable", 
    "scalable", 
    "scaleFactorId", 
    "sequenceId", 
    "size", 
    "texture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.applyType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.attachmentLogic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.crashModelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.factories.Attachment.getIconApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.hangarModelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.shared.gui_items.factories.Attachment.hasSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.leftModelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.factories.Attachment.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.modelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.factories.Attachment.previewTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.gui_items.factories.Attachment.rightModelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.gui_items.factories.Attachment.rotatable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.scalable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.scaleFactorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.sequenceId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.Attachment.texture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

**Additional Topics:** User Interface, Localization and Text, Graphics and Rendering

### gui.shared.gui_items.factories.Decal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Decal.canBeMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Decal"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.LootBox

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_LootBox__bonus", 
    "_LootBox__bonuses", 
    "_LootBox__category", 
    "_LootBox__guaranteedFrequency", 
    "_LootBox__guaranteedFrequencyName", 
    "_LootBox__historyName", 
    "_LootBox__id", 
    "_LootBox__invCount", 
    "_LootBox__isEnabled", 
    "_LootBox__lootBoxSystem", 
    "_LootBox__probabilityBonusLimit", 
    "_LootBox__probabilityBonusName", 
    "_LootBox__readFrequencyLimit", 
    "_LootBox__readProbabilityBonusLimit", 
    "_LootBox__readRerolls", 
    "_LootBox__rerollCurrency", 
    "_LootBox__rerollMaxAttempts", 
    "_LootBox__rerollPrices", 
    "_LootBox__statsName", 
    "_LootBox__type", 
    "_LootBox__updateByConfig", 
    "_compare", 
    "getBonusInfo", 
    "getBonuses", 
    "getCategory", 
    "getGuaranteedFrequency", 
    "getGuaranteedFrequencyName", 
    "getHistoryName", 
    "getID", 
    "getInventoryCount", 
    "getProbabilityBonusLimit", 
    "getProbabilityBonusLimitName", 
    "getRerollCurrency", 
    "getRerollMaxAttempts", 
    "getRerollPrices", 
    "getStatsName", 
    "getType", 
    "getUseStats", 
    "getUserName", 
    "isEnabled", 
    "isFree", 
    "isRerollable", 
    "update", 
    "updateCount"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox._LootBox__readFrequencyLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (limitsCfg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox._LootBox__readProbabilityBonusLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (limitsCfg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox._LootBox__readRerolls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rerollCfg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox._LootBox__updateByConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.gui_items.factories.LootBox._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getGuaranteedFrequency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getGuaranteedFrequencyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getHistoryName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimitName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getRerollCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.factories.LootBox.getRerollMaxAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getRerollPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getStatsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getUseStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.isFree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.isRerollable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.LootBox.updateCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.LootBox"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.factories.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.gui_items.factories.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.Paint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "color", 
    "gloss", 
    "metallic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Paint.color

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Paint.gloss

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Paint.metallic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style._Style__createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.alternateItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.canBeEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Style.changeableSlotTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getAdditionalOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, season, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getAlteredOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getAlternateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getDependenciesIntCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLvl, targetLvl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.iconByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.iconUrlByProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.is3D

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isEditable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isEditedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Style.isInstallableOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Style.isItemInstallable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isLockedOnVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Style.isProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.isProgressionPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.isProgressionRequired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.isProgressionRequiredCanBeEdited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.isProgressive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isWide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.isWithSerialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.maxProgressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy

### gui.shared.gui_items.factories.Style.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.rentCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Style.userTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.gui_items.factories.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.factories.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.gui_items.factories.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.gui_items.factories.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.factories.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.factories.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.factories.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.factories.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.factories.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.factories.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.factories.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.factories.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.factories.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.factories.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.gui_items.factories.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun._getDefaultAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun._getMaxAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.defaultAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.shared.gui_items.factories.VehicleGun.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isAutoReloadable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isAutoReloadableWithBoost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isClipGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isDamageMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isDualGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isLowChargeShotGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isNonPiercingDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** Damage and Destruction, User Interface, Penetration and Ricochets, Vehicles

### gui.shared.gui_items.factories.VehicleGun.isTwinGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.maxAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleGun.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleMechanicItem__getMechanicProperties", 
    "_VehicleMechanicItem__mechanic", 
    "_VehicleMechanicItem__vehIntCD", 
    "guiName", 
    "hasVideo", 
    "isHidden", 
    "mechanic", 
    "priority", 
    "rank", 
    "staticParams"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.guiName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.hasVideo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.mechanic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.rank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleMechanicItem.staticParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleRadio

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleRadio.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleRadio.iconName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.factories.VehicleRadio.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.factories.Style - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.is3D (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isEditable (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isRentable (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isRented (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getRentInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.rentCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.alternateItems (Runtime property descriptor)
- gui.shared.gui_items.factories.Style - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Style - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.gui_items.factories - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.factories.VehicleMechanicItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.staticParams (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.LootBox - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getHistoryName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getUseStats (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.updateCount (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getGuaranteedFrequency (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimitName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox._LootBox__readProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.isFree (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getRerollPrices (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getRerollCurrency (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getType (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.update (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getStatsName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getBonuses (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox._LootBox__readFrequencyLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox._LootBox__updateByConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getRerollMaxAttempts (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getCategory (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.isRerollable (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getGuaranteedFrequencyName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox._LootBox__readRerolls (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox - **DECLARES_METHOD** -> gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.level (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.factories.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleRadio - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleRadio - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleRadio.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleRadio - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleRadio.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleRadio - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleRadio.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Paint - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Paint.color (Runtime property descriptor)
- gui.shared.gui_items.factories.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Paint.gloss (Runtime property descriptor)
- gui.shared.gui_items.factories.Paint - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Paint.metallic (Runtime property descriptor)
- gui.shared.gui_items.factories.Decal - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Decal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Decal.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.sequenceId (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.hangarModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Attachment.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.crashModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.scalable (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Attachment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Attachment.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.attachmentLogic (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.leftModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.size (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.rotatable (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.modelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.texture (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.rightModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Attachment.applyType (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.radio (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.consumables (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.settings (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.gun (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.tags (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.chassis (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.canSell (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.turret (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.lock (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.type (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.engine (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isScout (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.crew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRented (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.name (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.level (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.health (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.invID (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.modules (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.outfits (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.xp (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.shells (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isElite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.modelState (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.role (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.userName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Modification - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Modification - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Modification.effects (Runtime property descriptor)
- gui.shared.gui_items.factories.Modification - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Modification.useNewWear (Runtime property descriptor)
- gui.shared.gui_items.factories.Modification - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Modification.modValue (Runtime class dictionary)
- gui.shared.gui_items.factories.Modification - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Modification.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.ROLES (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.ChassisMechanicItem - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.ChassisMechanicItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ChassisMechanicItem.getExtraStatuses (Runtime class dictionary)
- gui.shared.gui_items.factories - **IMPORTS** -> gui.shared.gui_items.badge (Runtime module namespace reference)
- gui.shared.gui_items.factories.EngineMechanicItem - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.ModuleMechanicItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.ModuleMechanicItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ModuleMechanicItem.getExtraStatuses (Runtime class dictionary)
- gui.shared.gui_items.factories.ModuleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ModuleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.factories.ModuleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ModuleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.factories.ModuleMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ModuleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.mechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.isModernMechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell._getFormatLongUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.isNonPiercingDamageMechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.count (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.getShellMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.level (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell._sortByType (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.longUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.longUserNameAbbr (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Shell.getAdvancedTooltipKey (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Shell.type (Runtime property descriptor)
- gui.shared.gui_items.factories.Emblem - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.ShellMechanicItem - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.ShellMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ShellMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ShellMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ShellMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ShellMechanicItem.mechanicSubtype (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.setContainer (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.invalidate (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.setSerialNumber (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.misc (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.diff (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.slots (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.id (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.style (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit._validateVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit._construct (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.turret (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.getContainer (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.removePreview (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.has (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.containers (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.itemsCounter (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.hull (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.chassis (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.copy (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.progressionLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.items (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.gun (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.patch (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.adjust (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.removeStyle (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.slotsData (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.isEqual (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.discard (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.itemsFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Outfit.pack (Runtime class dictionary)
- gui.shared.gui_items.factories - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.factories.VehicleTurret - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleTurret - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleTurret - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.factories.VehicleEngine - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleEngine - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleEngine.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleEngine.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.VehicleChassis.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.hasAutoSiege (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.isWheeledOnSpotRotationChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleChassis.isWheeledChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **INHERITS** -> skeletons.gui.shared.gui_items.IGuiItemsFactory (Runtime class __bases__)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.getCustomizationCls (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createCrewBook (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createCrewSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.GuiItemFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.AccountDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.AccountDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier._makeSeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier.getRated7x7SeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.AccountDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.factories.VehicleDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.VehicleDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleDossier.getCompactDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleFuelTank - **INHERITS** -> gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleFuelTank - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleFuelTank.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleFuelTank - **DECLARES_METHOD** -> gui.shared.gui_items.factories.VehicleFuelTank.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **INHERITS** -> gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.TankmanDossier - **INHERITS** -> gui.shared.gui_items.dossier.stats.TankmanDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__formatValueForUI (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier.getStats (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packWotPlus (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packStat (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getCurrentSkillIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__isNewSkillReady (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier._getStudyingBlock (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier - **DECLARES_METHOD** -> gui.shared.gui_items.factories.TankmanDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.GunMechanicItem - **INHERITS** -> gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.BattleBooster - **INHERITS** -> gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleBooster.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleBooster.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isAffectOnCrewLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getAffectedSkillUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleBooster.isForSale (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getCrewBonus (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleBooster.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.factories - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.factories.ProjectionDecal - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.formfactor (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.direction (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.previewIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.previewIconRes (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal - **DECLARES_METHOD** -> gui.shared.gui_items.factories.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Insignia - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Insignia.atlas (Runtime property descriptor)
- gui.shared.gui_items.factories.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Insignia.alphabet (Runtime property descriptor)
- gui.shared.gui_items.factories.Insignia - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Insignia.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.Inscription - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.Inscription - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Inscription.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.Camouflage - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.tilingSettings (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Camouflage.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.isFullRGB (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.scales (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Camouflage.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.imageOptions (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.palettes (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.rotation (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.tiling (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Camouflage.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PersonalNumber.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PersonalNumber.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PersonalNumber.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PersonalNumber.isMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PersonalNumber.fontInfo (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PersonalNumber.digitsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PersonalNumber.numberIconUrl (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PersonalNumber.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PersonalNumber.numberIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.Equipment - **INHERITS** -> gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Equipment.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Equipment.isBuiltIn (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Equipment.isTrigger (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Equipment.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Equipment.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Equipment.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.factories.Sequence - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Sequence - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Sequence.sequenceName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.boundInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.requiredToken (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization._getQuestsForToken (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.buyCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isRare (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getBoundVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isQuestsProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.hasBattleEffect (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isSummer (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.texture (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.mayApply (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isWinter (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.season (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.showDisabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isQuestInProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.fullCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isStyleOnly (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isDim (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isAllSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.specialEventName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.rarity (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.fullInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isHiddenInUI (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.groupID (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isNew (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.specialEventIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.specialEventTag (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.id (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isVehicleBound (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.priceGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.tags (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.installedCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.isLimited (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.progressionConditions (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.priceGroupTags (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.bonus (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isDesert (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.seasons (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.isEvent (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.Customization.groupUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization - **DECLARES_METHOD** -> gui.shared.gui_items.factories.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isExists (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.setState (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getState (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.clone (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem - **DECLARES_METHOD** -> gui.shared.gui_items.factories.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._bookData (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getBookType (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.isPersonal (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._crewBooksConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getBookTypeOrder (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getBookSpread (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.isForPurchase (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.inAccount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._crewBookTypesConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getBonusIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getNationID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.isForSale (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.userName (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.isCommon (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.level (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.getXP (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.CrewBook.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewBook.hasNoNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getIconID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.isNew (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getRarity (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getFirstName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getNewCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getSex (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin._skinData (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getLastName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.inAccount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getHistorical (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin - **DECLARES_METHOD** -> gui.shared.gui_items.factories.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **INHERITS** -> gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.getSubTypeName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.setLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.level (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.BattleAbility.shortFilterAlert (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.factories.BattleAbility.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.StatTracker - **INHERITS** -> gui.shared.gui_items.customization.c11n_items.Attachment (Runtime class __bases__)
- gui.shared.gui_items.factories.StatTracker - **DECLARES_PROPERTY** -> gui.shared.gui_items.factories.StatTracker.trackedStatistic (Runtime property descriptor)
- gui.shared.gui_items.factories.StatTracker - **DECLARES_METHOD** -> gui.shared.gui_items.factories.StatTracker.getStatValue (Runtime class dictionary)
- gui.shared.gui_items.factories.StatTracker - **DECLARES_METHOD** -> gui.shared.gui_items.factories.StatTracker.hasSlot (Runtime class dictionary)