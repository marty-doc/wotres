# fun_random.gui.feature.util.fun_mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.util.fun_mixins
- **Objects:** 80
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.feature.util.fun_mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunEventScope", 
    "FunEventType", 
    "FunProgressionWatcher", 
    "FunSubModeAccountSettings", 
    "FunSubModeHolder", 
    "FunSubModesWatcher", 
    "IFunRandomController", 
    "SELECTOR_BATTLE_TYPES", 
    "UNKNOWN_EVENT_ID", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "first", 
    "hasActiveProgression", 
    "hasAnySubMode", 
    "hasSingleSubMode", 
    "hasSpecifiedSubMode", 
    "logging", 
    "notifyCaller", 
    "selectorUtils", 
    "showFunRandomInfoPage", 
    "showFunRandomModeSubSelectorWindow", 
    "showFunRandomProgressionWindow", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.feature.util.fun_mixins.FunEventScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.feature.util.fun_mixins.FunEventScope._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunEventScope"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### fun_random.gui.feature.util.fun_mixins.FunEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.feature.util.fun_mixins.FunEventType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunEventType"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getSettings", 
    "isInfoPageShown", 
    "setInfoPageShown", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.isInfoPageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setInfoPageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "catchSubMode", 
    "getHoldingSubMode", 
    "releaseSubMode"
  ], 
  "bases": [
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.catchSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.getHoldingSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.releaseSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_mixins.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface

### fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.feature.util.fun_mixins.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.feature.util.fun_mixins._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### fun_random.gui.feature.util.fun_mixins.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### fun_random.gui.feature.util.fun_mixins.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### fun_random.gui.feature.util.fun_mixins.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_mixins.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### fun_random.gui.feature.util.fun_mixins.hasAnySubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.hasSingleSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.hasSpecifiedSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.util.fun_mixins.notifyCaller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### fun_random.gui.feature.util.fun_mixins.showFunRandomInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (infoPageUrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.feature.util.fun_mixins.showFunRandomModeSubSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### fun_random.gui.feature.util.fun_mixins.showFunRandomProgressionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- fun_random.gui.feature.util.fun_mixins - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins - **IMPORTS** -> logging (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.util.fun_mixins.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.catchSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.releaseSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder.getHoldingSubMode (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunEventType - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_mixins.FunEventScope - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.util.fun_mixins.FunEventScope - **DECLARES_METHOD** -> fun_random.gui.feature.util.fun_mixins.FunEventScope._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.util.fun_mixins - **IMPORTS** -> typing (Runtime module namespace reference)