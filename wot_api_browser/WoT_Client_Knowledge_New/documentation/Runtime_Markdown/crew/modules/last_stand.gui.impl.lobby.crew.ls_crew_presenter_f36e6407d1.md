# last_stand.gui.impl.lobby.crew.ls_crew_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.crew.ls_crew_presenter
- **Objects:** 48
- **Updated:** 2026-12-02 11:20:50

## Objects

### last_stand.gui.impl.lobby.crew.ls_crew_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/crew/ls_crew_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CrewPresenter", 
    "LSCrewPresenter", 
    "MAX_SKILL_LEVEL", 
    "absolute_import", 
    "checkForTags", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addPerkModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, state, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, skills, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, bonusType, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getPerkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skill, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCrewPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.checkForTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vTags, tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)