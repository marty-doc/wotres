# comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:36

## Objects

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/fight_btn_tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IComp7LightController", 
    "PrimeTimeStatus", 
    "R", 
    "_getPrimeTimeStatus", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getComp7LightFightBtnTooltipData", 
    "getRandomTooltipData", 
    "int2roman", 
    "makeTooltip"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.R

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

**Additional Topics:** XML and Game Configuration

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips._getPrimeTimeStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.getComp7LightFightBtnTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.getRandomTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, isInSquad)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)