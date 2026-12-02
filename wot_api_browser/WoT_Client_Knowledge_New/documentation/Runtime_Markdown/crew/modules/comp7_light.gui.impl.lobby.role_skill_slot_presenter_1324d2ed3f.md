# comp7_light.gui.impl.lobby.role_skill_slot_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.role_skill_slot_presenter
- **Objects:** 38
- **Updated:** 2026-12-02 10:58:45

## Objects

### comp7_light.gui.impl.lobby.role_skill_slot_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/role_skill_slot_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_LIGHT_TOOLTIPS", 
    "Comp7LightRoleSkillSlotPresenter", 
    "IComp7LightController", 
    "RoleSkillSlotPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.COMP7_LIGHT_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_INFO", 
    "COMP7_LIGHT_LOBBY_SET", 
    "COMP7_LIGHT_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_LIGHT_SELECTOR_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightRoleSkillSlotPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_roleSkillTooltipId"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._roleSkillTooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkill", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel", 
    "_RoleSkillSlotPresenter__updateRoleSkillSlot", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getVehicle", 
    "_modeController", 
    "_onLoading", 
    "_roleSkillTooltipId", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- comp7_light.gui.impl.lobby.role_skill_slot_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.COMP7_LIGHT_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter - **INHERITS** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.Comp7LightRoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.role_skill_slot_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)