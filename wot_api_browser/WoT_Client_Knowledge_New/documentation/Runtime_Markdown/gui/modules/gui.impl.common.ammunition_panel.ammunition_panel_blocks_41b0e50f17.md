# gui.impl.common.ammunition_panel.ammunition_panel_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.ammunition_panel.ammunition_panel_blocks
- **Objects:** 295
- **Updated:** 2026-12-02 11:06:09

## Objects

### gui.impl.common.ammunition_panel.ammunition_panel_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "Array", 
    "BaseAmmunitionSlot", 
    "BaseBlock", 
    "BattleAbilitiesBlock", 
    "BattleAbilityAmmunitionSlot", 
    "BattleBoostersBlock", 
    "ConsumablesBlock", 
    "EMPTY_NAME", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "ItemHighlightTypes", 
    "KeyboardSetting", 
    "NONE_ID", 
    "OptDeviceAmmunitionSlot", 
    "OptDeviceBlock", 
    "PLAYER_RANK", 
    "R", 
    "ShellAmmunitionSlot", 
    "ShellsBlock", 
    "SlotCategories", 
    "SpecializationModel", 
    "TankSetupConstants", 
    "_MIN_MECHANIC_PRIORITY", 
    "absolute_import", 
    "backport", 
    "createShellMechanicsModels", 
    "dependency", 
    "fillViewModelsArray", 
    "getCategoriesMask", 
    "searchRankForSlot", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getCategoryImgSource", 
    "getHighlightType", 
    "getIconName", 
    "getId", 
    "getImageName", 
    "getImageSource", 
    "getIntCD", 
    "getIsInstalled", 
    "getIsMountedMoreThanOne", 
    "getItemInstalledSetupIdx", 
    "getKeyName", 
    "getOverlayType", 
    "getWithAttention", 
    "setCategoryImgSource", 
    "setHighlightType", 
    "setIconName", 
    "setId", 
    "setImageName", 
    "setImageSource", 
    "setIntCD", 
    "setIsInstalled", 
    "setIsMountedMoreThanOne", 
    "setItemInstalledSetupIdx", 
    "setKeyName", 
    "setOverlayType", 
    "setWithAttention"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getCategoryImgSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getWithAttention

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setCategoryImgSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setWithAttention

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BaseBlock__updateSlotKeyName", 
    "_createAmmunitionSlot", 
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateAmmunitionSlot", 
    "_updateEmptySlot", 
    "_updateSlotWithItem", 
    "_updateSlots", 
    "adapt", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createAmmunitionSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateAmmunitionSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateEmptySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.adapt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, isFirst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleAbilitiesBlock__epicMetaGameCtrl", 
    "_BattleAbilitiesBlock__sessionProvider", 
    "_RANK", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlotCategoryName", 
    "_setRankIcon", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSlotCategoryName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._setRankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getRank", 
    "setLevel", 
    "setRank"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.EMPTY_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

empty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.FLBattleReservesModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_get", 
    "_getDefault", 
    "_set", 
    "app", 
    "getCurrentMapping", 
    "getDefaultValue", 
    "getKeyName", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.ControlSetting"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._getDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getCurrentMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.setSystemValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Platform and System Integration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getActiveSpecsMask", 
    "getIsIncompatible", 
    "getLevel", 
    "getSpecializationsType", 
    "setActiveSpecsMask", 
    "setIsIncompatible", 
    "setLevel", 
    "specializations"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getActiveSpecsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getIsIncompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getSpecializationsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setActiveSpecsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setIsIncompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.specializations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlot", 
    "_updateEmptySlot", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "_updateSpecializations", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateEmptySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateOverlayAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSpecializations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotModel, slotItem, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK.getPlayerRankByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.R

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

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIsInfinity", 
    "getMechanics", 
    "getMechanicsType", 
    "setCount", 
    "setIsInfinity", 
    "setMechanics"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getIsInfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanicsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setIsInfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._ShellsBlock__isAmmoNotFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getAmmunitionSlotModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._updateSlotWithItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, idx, slotItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.createBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.updateBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.ammunition_panel_blocks._MIN_MECHANIC_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.createShellMechanicsModels

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.getCategoriesMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (categories)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.ammunition_panel_blocks.searchRankForSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotIdx, slotEventsConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._BaseBlock__updateSlotKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._createAmmunitionSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.updateBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateEmptySlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock.adapt (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateAmmunitionSlot (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._getSectionLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock._updateSlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getSpecializationsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setIsIncompatible (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setActiveSpecsMask (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getActiveSpecsMask (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.setLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.specializations (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot.getIsIncompatible (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.setRank (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot.getRank (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilityAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.SpecializationModel._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.FLBattleReservesModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getOverlayType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getCategoryImgSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setHighlightType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setWithAttention (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIntCD (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIconName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setCategoryImgSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setImageSource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getHighlightType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getIconName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getWithAttention (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getImageName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setOverlayType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setIntCD (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseAmmunitionSlot.setKeyName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.invalidate (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addMap (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addReal (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addResource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setBool (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addBool (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addArray (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setReal (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setMap (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setString (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addString (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.addNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setResource (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setNumber (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.transaction (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.removeValues (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.clear (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.remove (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.getValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array._gorg (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.setArray (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.Array.reserve (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getInstalled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSectionName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._setRankIcon (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getSlotCategoryName (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock.createBlock (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._getLayout (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleAbilitiesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getIsInfinity (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanics (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getMechanicsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setIsInfinity (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.getCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellAmmunitionSlot.setMechanics (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **INHERITS** -> account_helpers.settings_core.options.ControlSetting (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getDefaultValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.app (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._set (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._get (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getCurrentMapping (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting._getDefault (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.setSystemValue (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.ammunition_panel_blocks.KeyboardSetting.getKeyName (Runtime class dictionary)