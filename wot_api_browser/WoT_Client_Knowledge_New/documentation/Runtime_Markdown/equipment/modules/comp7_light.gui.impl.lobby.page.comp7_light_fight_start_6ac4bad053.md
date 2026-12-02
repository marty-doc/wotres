# comp7_light.gui.impl.lobby.page.comp7_light_fight_start

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.page.comp7_light_fight_start
- **Objects:** 32
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_fight_start.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightFightStartPresenter", 
    "FightStartPresenter", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightFightStartPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.lobby.page.fight_start.FightStartPresenter"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__createTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** User Interface, Localization and Text

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onFightButtonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController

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

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter - **INHERITS** -> gui.impl.lobby.page.fight_start.FightStartPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)