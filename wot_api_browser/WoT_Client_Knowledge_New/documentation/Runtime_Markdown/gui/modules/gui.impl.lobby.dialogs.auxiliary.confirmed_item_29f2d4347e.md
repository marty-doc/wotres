# gui.impl.lobby.dialogs.auxiliary.confirmed_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.auxiliary.confirmed_item
- **Objects:** 177
- **Updated:** 2026-12-02 11:11:44

## Objects

### gui.impl.lobby.dialogs.auxiliary.confirmed_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BuyPriceModelBuilder", 
    "CTX_VEHICLE_INV_ID", 
    "ConfirmedArtefact", 
    "ConfirmedBattleAbility", 
    "ConfirmedBattleBooster", 
    "ConfirmedDualGun", 
    "ConfirmedItem", 
    "ConfirmedItemModel", 
    "ConfirmedItemWarningTypes", 
    "ConfirmedModule", 
    "ConfirmedOptDevice", 
    "ConfirmedPostProgressionActionItem", 
    "ConfirmedPostProgressionPairModification", 
    "ConfirmedShell", 
    "DependsOnDevicesWarning", 
    "FITTING_TYPES", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "IWotPlusController", 
    "ItemHighlightTypes", 
    "PairModificationsWillBeDemount", 
    "R", 
    "REQ_CRITERIA", 
    "SUPPORTED_TYPES", 
    "backport", 
    "dependency", 
    "getHighlightsTypeByItem", 
    "getOverlayTypeByItem", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.CTX_VEHICLE_INV_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleInvID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getHighlightsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource", 
    "getLevel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getHighlightsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ConfirmedBattleBooster__getBoosterReplaceCriteria", 
    "_ConfirmedBattleBooster__itemsCache", 
    "_setWarnings", 
    "createFromGUIItem", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._ConfirmedBattleBooster__getBoosterReplaceCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._setWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ctx", 
    "_item", 
    "_setWarnings", 
    "_warnings", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getCofirmedItemViewModel", 
    "getHighlightsType", 
    "getImageSource", 
    "getLevel", 
    "getName", 
    "getOptItemDescKey", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getTypeID", 
    "getWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem._setWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.canUseDemountKit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getCofirmedItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getHighlightsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOptItemDescKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "demountPrice", 
    "getDemountPriceType", 
    "getHighlightType", 
    "getImageSource", 
    "getLevel", 
    "getName", 
    "getOptItemDescKey", 
    "getOverlayType", 
    "setHighlightType", 
    "setImageSource", 
    "setLevel", 
    "setName", 
    "setOptItemDescKey", 
    "setOverlayType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.demountPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getDemountPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOptItemDescKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOptItemDescKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEPENDS_ON_DEVICES", 
    "PAIR_MODIFICATIONS_WILL_BE_DEMOUNT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes._member_type_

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
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConfirmedOptDevice__itemsCache", 
    "_ConfirmedOptDevice__wotPlus", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getOptItemDescKey", 
    "getRemovalPrice"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.canUseDemountKit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getOptItemDescKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConfirmedPostProgressionActionItem__itemsCache", 
    "createFromGUIItem", 
    "getImageSource", 
    "getLevel", 
    "getName"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ConfirmedPostProgressionPairModification__itemsCache", 
    "_setWarnings", 
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification._setWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getHighlightsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.createFromGUIItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DependsOnDevicesWarning__devicesName", 
    "getDevicesName", 
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getDevicesName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.FITTING_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.getHighlightsTypeByItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.getOverlayTypeByItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.demountPrice (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getDemountPriceType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._ConfirmedBattleBooster__getBoosterReplaceCriteria (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getCofirmedItemViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getTypeID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning - **INHERITS** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getDevicesName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getType (Runtime class dictionary)