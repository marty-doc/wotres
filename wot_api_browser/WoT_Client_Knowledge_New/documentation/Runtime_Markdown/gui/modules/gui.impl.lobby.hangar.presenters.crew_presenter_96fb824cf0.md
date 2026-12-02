# gui.impl.lobby.hangar.presenters.crew_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.crew_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:09

## Objects

### gui.impl.lobby.hangar.presenters.crew_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "AVAILABLE_NAMES", 
    "BonusSkillsModel", 
    "BuildedMessage", 
    "BuiltMessage", 
    "CACHE_SYNC_REASON", 
    "CrewConstants", 
    "CrewHeaderTooltipView", 
    "CrewModel", 
    "CrewPresenter", 
    "CustomSkills", 
    "DOG", 
    "EmptySkillTooltip", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IAppLoader", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "IdleCrewBonus", 
    "MAX_SKILL_LEVEL", 
    "NO_TANKMAN", 
    "NamedTuple", 
    "OrderedDict", 
    "PerkModel", 
    "PyResAccessor", 
    "R", 
    "REQ_CRITERIA", 
    "SlotModel", 
    "SystemMessages", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "Tankman", 
    "TankmanModel", 
    "TooltipConstants", 
    "Union", 
    "VehicleBonusDetailModel", 
    "VehicleTmenXPAccelerator", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "createBackportTooltipContent", 
    "decorators", 
    "dependency", 
    "descriptor", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getIconResourceName", 
    "getLessMasteredIDX", 
    "getTmanNewSkillCount", 
    "int2roman", 
    "isTagsSetOk", 
    "isTankmanSkillIrrelevant", 
    "iteritems", 
    "itervalues", 
    "renewableSubscriptionsConfigSchema", 
    "setCrewSlots", 
    "showBarracks", 
    "showChangeCrewMember", 
    "showPersonalCase", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getNewCount", 
    "getRole", 
    "getSkills", 
    "getSkillsType", 
    "getTrainingProgress", 
    "setNewCount", 
    "setRole", 
    "setSkills", 
    "setTrainingProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getNewCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getTrainingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setNewCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setTrainingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BuildedMessage(text, iconFrom, iconTo, vehFromCD, vehToCD)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconFrom", 
    "iconTo", 
    "text", 
    "vehFromCD", 
    "vehToCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BuildedMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BuildedMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.iconFrom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.iconTo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.vehFromCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.vehToCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BuiltMessage(text, iconFrom, iconTo, vehFromCD, vehToCD)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconFrom", 
    "iconTo", 
    "text", 
    "vehFromCD", 
    "vehToCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BuiltMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BuiltMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.iconFrom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.iconTo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.vehFromCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.vehToCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idleCrewBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addPerkModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, state, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, skills, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, bonusType, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getPerkState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skill, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._createTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getCrewPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CUSTOM_CREW_MAP", 
    "OFFSPRING_BROTHERHOOD", 
    "SABATON_BROTHERHOOD", 
    "WITCHES_BROTHERHOOD", 
    "YHA_BROTHERHOOD", 
    "_getCustomSkill", 
    "getCustomSkill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills._getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillName, customCrewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills.getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.DOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Enum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Enum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE_ON_ANOTHER_VEHICLE", 
    "ACTIVE_ON_CURRENT_VEHICLE", 
    "DISABLED", 
    "ENABLED", 
    "INCOMPATIBLE_WITH_CURRENT_VEHICLE", 
    "INVISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "COMMANDER_ROLE", 
    "DRIVER_ROLE", 
    "GUNNER_ROLE", 
    "LOADER_ROLE", 
    "RADIOMAN_ROLE", 
    "_initialize", 
    "getId", 
    "getRoles", 
    "getRolesType", 
    "getTankmanId", 
    "setId", 
    "setRoles", 
    "setTankmanId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getRolesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.Tankman"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_initialize", 
    "getBonusSkills", 
    "getBonusSkillsType", 
    "getCrewSkinId", 
    "getCurrentVehicleSkillsEfficiency", 
    "getCustomizedSkin", 
    "getFullName", 
    "getId", 
    "getIsInNativeTank", 
    "getLevel", 
    "getLockedByVehicle", 
    "getMaxLevelAchieved", 
    "getNation", 
    "getNativeVehicleType", 
    "getNewBonusPerksCount", 
    "getNewPerksCount", 
    "getPerks", 
    "getPerksType", 
    "getQuickTraining", 
    "getRole", 
    "getSkillsEfficiency", 
    "getSkillsEfficiencyXP", 
    "getTankmanSuitable", 
    "getTrainingProgress", 
    "getVehicleBonusDetails", 
    "getVehicleBonusDetailsType", 
    "getVehicleBonusType", 
    "nativeVehicle", 
    "setBonusSkills", 
    "setCrewSkinId", 
    "setCurrentVehicleSkillsEfficiency", 
    "setCustomizedSkin", 
    "setFullName", 
    "setId", 
    "setIsInNativeTank", 
    "setLevel", 
    "setLockedByVehicle", 
    "setMaxLevelAchieved", 
    "setNation", 
    "setNewBonusPerksCount", 
    "setNewPerksCount", 
    "setPerks", 
    "setQuickTraining", 
    "setRole", 
    "setSkillsEfficiency", 
    "setSkillsEfficiencyXP", 
    "setTankmanSuitable", 
    "setTrainingProgress", 
    "setVehicleBonusDetails", 
    "vehicleBonus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getBonusSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCrewSkinId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCurrentVehicleSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCustomizedSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getIsInNativeTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getMaxLevelAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNativeVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNewBonusPerksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNewPerksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getPerks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getPerksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getQuickTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getSkillsEfficiencyXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getTankmanSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getTrainingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusDetailsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.nativeVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCrewSkinId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCurrentVehicleSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCustomizedSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setIsInNativeTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setMaxLevelAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNewBonusPerksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNewPerksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setPerks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setQuickTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setSkillsEfficiencyXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setTankmanSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setTrainingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setVehicleBonusDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.vehicleBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.crew_presenter.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.g_currentVehicle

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.getLessMasteredIDX

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.isTagsSetOk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.isTankmanSkillIrrelevant

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman, skill)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.crew_presenter.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.crew_presenter.setCrewSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.showBarracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (location=, nationID=, tankType=, role=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.showChangeCrewMember

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.showPersonalCase

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.crew_presenter.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IdleCrewBonus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setBonusSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getTrainingProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNewPerksCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getQuickTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.nativeVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNewPerksCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCurrentVehicleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNewBonusPerksCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setRole (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getBonusSkillsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusDetailsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusDetails (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setNewBonusPerksCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getNativeVehicleType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.vehicleBonus (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setTrainingProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getTankmanSuitable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getRole (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setIsInNativeTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCrewSkinId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setQuickTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getVehicleBonusType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getPerksType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setMaxLevelAchieved (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getPerks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCustomizedSkin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getIsInNativeTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setPerks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getMaxLevelAchieved (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCurrentVehicleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getBonusSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setTankmanSuitable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setSkillsEfficiencyXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setCrewSkinId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setVehicleBonusDetails (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getCustomizedSkin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.getSkillsEfficiencyXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel.setId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.num (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.values (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.items (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PyResAccessor.length (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewHeaderTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.ROLES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Tankman - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.vehFromCD (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.text (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.iconTo (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.vehToCD (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuiltMessage.iconFrom (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.vehFromCD (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.text (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.iconTo (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.vehToCD (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.BuildedMessage.iconFrom (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setRoles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getRoles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getTankmanId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.getRolesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.SlotModel.setTankmanId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.Enum - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.crew_presenter - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills._getCustomSkill (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CustomSkills.getCustomSkill (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setNewCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getNewCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setRole (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.setTrainingProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getTrainingProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.BonusSkillsModel.getRole (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._createTankmanModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.crew_presenter - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.PerkModel.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getVehicleNation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setVehicleNation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setHasDog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getBerthsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getHasDog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getCrewType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setAcceleratedTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setIntensiveTraining (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.CrewModel.setBerthsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.setBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.getBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleBonusDetailModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.EmptySkillTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.EmptySkillTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.EmptySkillTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleTmenXPAccelerator - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleTmenXPAccelerator._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.VehicleTmenXPAccelerator - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.VehicleTmenXPAccelerator._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.crew_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)