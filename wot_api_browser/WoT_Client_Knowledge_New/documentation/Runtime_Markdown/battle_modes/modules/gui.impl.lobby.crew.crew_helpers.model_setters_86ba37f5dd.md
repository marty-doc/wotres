# gui.impl.lobby.crew.crew_helpers.model_setters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_helpers.model_setters
- **Objects:** 95
- **Updated:** 2026-12-02 11:11:24

## Objects

### gui.impl.lobby.crew.crew_helpers.model_setters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BARRACK_RECRUIT_BG_DYN", 
    "CrewConstants", 
    "CrewSkillListModel", 
    "CrewSkillModel", 
    "IItemsCache", 
    "ISpecialSoundCtrl", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "NPS", 
    "R", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillLvlFormatter", 
    "SkillProgressionModel", 
    "TYPE_CHECKING", 
    "TankmanCardState", 
    "TankmanKind", 
    "TankmanLocation", 
    "TankmanRole", 
    "chain", 
    "defaultdict", 
    "dependency", 
    "fillVehicleInfo", 
    "getCrewWidgetTmanSkillModelNPS", 
    "getIconBackground", 
    "getNewSkillCrewWidgetTmanSkillModelNPS", 
    "getTankmanSkill", 
    "getTmanNewSkillCount", 
    "ifWGMAvailableButtonUpdate", 
    "math", 
    "setRecruitTankmanModel", 
    "setReplacedTankmanModel", 
    "setSkillProgressionModel", 
    "setTankmanModel", 
    "setTankmanRestoreInfo", 
    "setTmanBonusSkillsModel", 
    "setTmanMajorSkillsModel", 
    "setTmanSkillsModel", 
    "skillModelSetup", 
    "time_utils"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.BARRACK_RECRUIT_BG_DYN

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonusSkills", 
    "getBonusSkillsType", 
    "getMajorSkills", 
    "getMajorSkillsType", 
    "getSkillsEfficiency", 
    "setBonusSkills", 
    "setMajorSkills", 
    "setSkillsEfficiency"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCustomName", 
    "setCustomName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.getCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.setCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.MAX_SKILLS_EFFICIENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.NPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SKILL_EFFICIENCY_UNTRAINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formatLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formattedSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.intSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.isSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.lvlCostXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.makeRealLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.realSkillLvl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.residualXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.roundLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (realNumber, ndig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCurrentXpValue", 
    "getDiscountValue", 
    "getIsLocked", 
    "getIsMaxSkillLevel", 
    "getSkillProgress", 
    "getTotalXpValue", 
    "getZeroSkillsCount", 
    "setCurrentXpValue", 
    "setDiscountValue", 
    "setIsLocked", 
    "setIsMaxSkillLevel", 
    "setSkillProgress", 
    "setTotalXpValue", 
    "setZeroSkillsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getCurrentXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsMaxSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getSkillProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getTotalXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getZeroSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setCurrentXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsMaxSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setSkillProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setTotalXpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setZeroSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISMISSED", 
    "RECRUIT", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ANY", 
    "COMMANDER", 
    "DRIVER", 
    "GUNNER", 
    "LOADER", 
    "RADIOMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.chain"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.chain"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.getCrewWidgetTmanSkillModelNPS

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.model_setters.getIconBackground

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resurceID=, dynIconName=, dynPath=ResAccessor(resId=36460, path=R.images.gui.maps.icons.tankmen.windows.recruits.r)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.getNewSkillCrewWidgetTmanSkillModelNPS

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level=, isZero=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Equipment and Consumables

### gui.impl.lobby.crew.crew_helpers.model_setters.getTankmanSkill

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.getTmanNewSkillCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.ifWGMAvailableButtonUpdate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vm, itemsCache, button, checkIsPriceSelected)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.setRecruitTankmanModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.setReplacedTankmanModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tm, tman, tmanNativeVeh)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.setSkillProgressionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vm, tankman, skillIndex, isZero)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.crew.crew_helpers.model_setters.setTankmanModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.crew_helpers.model_setters.setTankmanRestoreInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanBonusSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanMajorSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanSkillsModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_helpers.model_setters.skillModelSetup

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.chain - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.chain - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.chain.next (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.getCustomName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.setCustomName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getCurrentXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setDiscountValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setCurrentXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getZeroSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setTotalXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setZeroSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getTotalXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getDiscountValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters - **IMPORTS** -> math (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole._member_type_ (Runtime class dictionary)