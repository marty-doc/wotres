# gui.shared.tooltips.builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.builders
- **Objects:** 105
- **Updated:** 2026-12-02 11:17:11

## Objects

### gui.shared.tooltips.builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ADVANCED_COMPLEX_TOOLTIPS", 
    "AdvancedBuilder", 
    "AdvancedComplexBuilder", 
    "AdvancedDataBuilder", 
    "AdvancedTooltipWindowBuilder", 
    "Any", 
    "BuildersCollection", 
    "ComplexBuilder", 
    "ConditionBuilder", 
    "DISABLED_ITEMS_ID", 
    "DataBuilder", 
    "DefaultFormatBuilder", 
    "ISettingsCore", 
    "LazyBuildersCollection", 
    "OptionalDevice", 
    "SimpleBuilder", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipBuilder", 
    "TooltipWindowBuilder", 
    "_logger", 
    "absolute_import", 
    "advanced", 
    "complex_formatters", 
    "contexts", 
    "dependency", 
    "importlib", 
    "logging"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AdvancedBuilder__settingsCore", 
    "_getDisableAnimFlag", 
    "_setDisableAnimFlag"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.TooltipBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedBuilder._getDisableAnimFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedBuilder._setDisableAnimFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedComplexBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedComplexBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedComplexBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedComplexBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedComplexBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedDataBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_adProvider", 
    "_buildData", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedDataBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedDataBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedDataBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedDataBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_adProvider", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_builders", 
    "addBuilder", 
    "clear", 
    "getBuilder", 
    "linkages", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection.addBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, builder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection.getBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection.linkages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.BuildersCollection.total

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.BuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ComplexBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "advanced_ComplexTooltip", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ComplexBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ComplexBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ComplexBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ComplexBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ConditionBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_check", 
    "_defaultLinkage", 
    "_format", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ConditionBuilder._check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ConditionBuilder._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, formatType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ConditionBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ConditionBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DISABLED_ITEMS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12793

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DataBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildData", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.SimpleBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DataBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.DataBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DataBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.DataBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DefaultFormatBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_check"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.ConditionBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.DefaultFormatBuilder._check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.DefaultFormatBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.builders.LazyBuildersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_load", 
    "clear", 
    "getBuilder"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.BuildersCollection"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.LazyBuildersCollection._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.LazyBuildersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.LazyBuildersCollection.getBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.LazyBuildersCollection"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.OptionalDevice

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

### gui.shared.tooltips.builders.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.OptionalDevice"
}

### gui.shared.tooltips.builders.SimpleBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.TooltipBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.SimpleBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.SimpleBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.tooltips.builders.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_linkage", 
    "_provider", 
    "_tooltipType", 
    "build", 
    "linkage", 
    "provider", 
    "supportAdvanced", 
    "tooltipType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder.linkage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder.provider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipBuilder.tooltipType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.builders.TooltipBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipWindowBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders.TooltipWindowBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.builders.TooltipWindowBuilder"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.builders._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.shared.tooltips.builders.TooltipBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.TooltipBuilder - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.TooltipBuilder.tooltipType (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.TooltipBuilder.linkage (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.TooltipBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.TooltipBuilder - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.TooltipBuilder.provider (Runtime property descriptor)
- gui.shared.tooltips.builders.TooltipBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.TooltipBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.ComplexBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.ComplexBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ComplexBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.ComplexBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ComplexBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.SimpleBuilder - **INHERITS** -> gui.shared.tooltips.builders.TooltipBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.SimpleBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.SimpleBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.level (Runtime property descriptor)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.builders.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.tooltips.builders.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.tooltips.builders.BuildersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.BuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.BuildersCollection.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.BuildersCollection.addBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.BuildersCollection.linkages (Runtime property descriptor)
- gui.shared.tooltips.builders.BuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.BuildersCollection.getBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.BuildersCollection - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.BuildersCollection.total (Runtime property descriptor)
- gui.shared.tooltips.builders - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.builders.AdvancedComplexBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedComplexBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedComplexBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedComplexBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedComplexBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.tooltips.builders.LazyBuildersCollection - **INHERITS** -> gui.shared.tooltips.builders.BuildersCollection (Runtime class __bases__)
- gui.shared.tooltips.builders.LazyBuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.LazyBuildersCollection.getBuilder (Runtime class dictionary)
- gui.shared.tooltips.builders.LazyBuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.LazyBuildersCollection.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.LazyBuildersCollection - **DECLARES_METHOD** -> gui.shared.tooltips.builders.LazyBuildersCollection._load (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.builders.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.builders.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.builders - **IMPORTS** -> gui.shared.tooltips.complex_formatters (Runtime module namespace reference)
- gui.shared.tooltips.builders - **IMPORTS** -> gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.shared.tooltips.builders.TooltipWindowBuilder - **INHERITS** -> gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.TooltipWindowBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.TooltipWindowBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.DefaultFormatBuilder - **INHERITS** -> gui.shared.tooltips.builders.ConditionBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.DefaultFormatBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.DefaultFormatBuilder._check (Runtime class dictionary)
- gui.shared.tooltips.builders - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.tooltips.builders - **IMPORTS** -> importlib (Runtime module namespace reference)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedTooltipWindowBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedDataBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedDataBuilder._buildData (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedDataBuilder.supportAdvanced (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedBuilder - **INHERITS** -> gui.shared.tooltips.builders.TooltipBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.AdvancedBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedBuilder._getDisableAnimFlag (Runtime class dictionary)
- gui.shared.tooltips.builders.AdvancedBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.AdvancedBuilder._setDisableAnimFlag (Runtime class dictionary)
- gui.shared.tooltips.builders - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.builders.DataBuilder - **INHERITS** -> gui.shared.tooltips.builders.SimpleBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.DataBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.DataBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.DataBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.DataBuilder._buildData (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder - **INHERITS** -> gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.shared.tooltips.builders.ConditionBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ConditionBuilder._check (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ConditionBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.builders.ConditionBuilder - **DECLARES_METHOD** -> gui.shared.tooltips.builders.ConditionBuilder._format (Runtime class dictionary)
- gui.shared.tooltips.builders - **IMPORTS** -> gui.shared.tooltips.advanced (Runtime module namespace reference)