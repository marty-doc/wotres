# gui.impl.lobby.dog_tags.dog_tags_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.dog_tags_view
- **Objects:** 274
- **Updated:** 2026-12-02 11:11:53

## Objects

### gui.impl.lobby.dog_tags.dog_tags_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/dog_tags_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "AnimatedDogTagComposer", 
    "BigWorld", 
    "ComponentPurpose", 
    "ComponentViewType", 
    "DEFAULT_DOG_TAGS_TAB", 
    "DOG_TAGS_CONFIG", 
    "DOG_TAG_INFO_PAGE_KEY", 
    "DedicationTooltip", 
    "DedicationTooltipModel", 
    "DogTagComposerLobby", 
    "DogTagsAccountHelper", 
    "DogTagsView", 
    "DogTagsViewKeys", 
    "DogTagsViewLogger", 
    "DogTagsViewModel", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GradesTooltip", 
    "ILobbyContext", 
    "IWebController", 
    "R", 
    "RankedEfficiencyTooltip", 
    "ThreeMonthsTooltip", 
    "ThreeMonthsTooltipModel", 
    "TriumphTooltip", 
    "TriumphTooltipModel", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WWISE", 
    "_logger", 
    "args2params", 
    "attrgetter", 
    "backport", 
    "componentConfigAdapter", 
    "defaultdict", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCurrentLocalServerTimestamp", 
    "getLobbyStateMachine", 
    "getTimeStructInLocal", 
    "logging", 
    "showBrowserOverlayView", 
    "switchHangarOverlaySoundFilter", 
    "typing", 
    "userSettings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillItemsArray", 
    "fillAnimatedDogTags", 
    "fillEntryPoint", 
    "fillModel", 
    "fillRequiredAchievement", 
    "getInitialIndex", 
    "getSelectedDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer._fillItemsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, components, unlockedIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, unlockKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getInitialIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArray, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BASE", 
    "COUPLED", 
    "DEDICATION", 
    "RANKED_SKILL", 
    "SKILL", 
    "TRIUMPH", 
    "TRIUMPH_MEDAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DEFAULT_DOG_TAGS_TAB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DOG_TAGS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dog_tags_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.DOG_TAG_INFO_PAGE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getComponentTitle", 
    "getCurrentGrade", 
    "getGradeValues", 
    "getProgressNumberType", 
    "setComponentTitle", 
    "setCurrentGrade", 
    "setGradeValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getGradeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setGradeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DogTagComposerLobby__getComponentProgress", 
    "_DogTagComposerLobby__getUnlockThresholdForGrade", 
    "_createSection", 
    "_fillComponentModel", 
    "_fillItems", 
    "_fillSectionArray", 
    "_getCorrespondingCompModel", 
    "_getDossier", 
    "_getSortedKeys", 
    "_getVisibleComponents", 
    "_limitedUIController", 
    "fillEntryPoint", 
    "fillGrid", 
    "fillModel", 
    "getSelectedDogTag", 
    "isDogTagEquipped", 
    "lobbyContext", 
    "updateComponentModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._createSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, unlockedIds, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, itemsArray, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillSectionArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, components, unlockedComponents, sectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getCorrespondingCompModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewModel, comp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getSortedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getVisibleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (unlockedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.isDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.updateComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleResetNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleSynchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._makeDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (clanProfile, playerDT)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.equipDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (background, engraving)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDTForComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDogTagComponentForAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getSkillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnlockedComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCoupledComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCustomizableComps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.isSynchronized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.lockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setProgressDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockAllComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockComponentsDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updatePlayerDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVictimsDogTag, showDogTagToKiller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_DogTagsView__getComponentTabIdx", 
    "_DogTagsView__getSelectedTabIdx", 
    "_DogTagsView__isAnimatedDogTagEquipped", 
    "_DogTagsView__onBack", 
    "_DogTagsView__onDogTagDataChanged", 
    "_DogTagsView__onEquip", 
    "_DogTagsView__onInfoButtonClicked", 
    "_DogTagsView__onNewComponentHover", 
    "_DogTagsView__onOnboardingCloseClick", 
    "_DogTagsView__onPlayVideo", 
    "_DogTagsView__onServerSettingsChange", 
    "_DogTagsView__onTabSelected", 
    "_DogTagsView__onUpdateSelectedDT", 
    "_DogTagsView__switchTab", 
    "_DogTagsView__update", 
    "_DogTagsView__updateNotificationCounters", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_markComponentAsViewed", 
    "_onLoading", 
    "_soundsOnExit", 
    "_webCtrl", 
    "createToolTipContent", 
    "getCurrentDogTag", 
    "highlightComponent", 
    "lobbyContext", 
    "selectedBackground", 
    "selectedEngraving", 
    "setSelectedToEquippedDogTag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getComponentTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getSelectedTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (highlightedComponentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__isAnimatedDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onDogTagDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onInfoButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onNewComponentHover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onOnboardingCloseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onPlayVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onUpdateSelectedDT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__switchTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__updateNotificationCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._markComponentAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._soundsOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.getCurrentDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.highlightComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, highlightedComponentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedBackground

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedEngraving

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.setSelectedToEquippedDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "ANIMATED_DOG_TAG", 
    "DOG_TAG", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_parentScreen", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_initialize", 
    "equippedDogTag", 
    "getBackgroundGrid", 
    "getBackgroundGridType", 
    "getEngravingGrid", 
    "getEngravingGridType", 
    "getEquippedDogTagType", 
    "getIsAnimatedDogTagSelected", 
    "getIsTopView", 
    "getNewBackgroundComponentCount", 
    "getNewEngravingComponentCount", 
    "getNewEngravingDedicationCount", 
    "getNewEngravingSkillCount", 
    "getNewEngravingTriumphCount", 
    "getOnboardingEnabled", 
    "getTab", 
    "onBack", 
    "onEquip", 
    "onInfoButtonClick", 
    "onNewComponentHover", 
    "onOnboardingCloseClick", 
    "onPlayVideo", 
    "onReset", 
    "onTabSelect", 
    "onUpdateSelectedDT", 
    "setBackgroundGrid", 
    "setEngravingGrid", 
    "setIsAnimatedDogTagSelected", 
    "setIsTopView", 
    "setNewBackgroundComponentCount", 
    "setNewEngravingComponentCount", 
    "setNewEngravingDedicationCount", 
    "setNewEngravingSkillCount", 
    "setNewEngravingTriumphCount", 
    "setOnboardingEnabled", 
    "setTab"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.equippedDogTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGridType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGridType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEquippedDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsAnimatedDogTagSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsTopView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewBackgroundComponentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingComponentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingDedicationCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingSkillCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingTriumphCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getOnboardingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setBackgroundGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setEngravingGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsAnimatedDogTagSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsTopView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewBackgroundComponentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingComponentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingDedicationCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingSkillCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingTriumphCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setOnboardingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.dog_tags_view.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.R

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

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RankedEfficiencyTooltip__addCurrentSeason", 
    "_RankedEfficiencyTooltip__addFutureSeasons", 
    "_RankedEfficiencyTooltip__addPassedSeasons", 
    "_RankedEfficiencyTooltip__checkInLeague", 
    "_RankedEfficiencyTooltip__getPassedSeasonEfficiency", 
    "_RankedEfficiencyTooltip__getSeasonModel", 
    "_RankedEfficiencyTooltip__itemsCache", 
    "_RankedEfficiencyTooltip__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getMonthRes", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._getMonthRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (monthNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCurrentMonth", 
    "getHighlightedIndex", 
    "getMonthNames", 
    "getMonthlyValues", 
    "getProgressNumberType", 
    "setCurrentMonth", 
    "setHighlightedIndex", 
    "setMonthNames", 
    "setMonthlyValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getCurrentMonth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getHighlightedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthlyValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setCurrentMonth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setHighlightedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthlyValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getComponentTitle", 
    "getCurrentGrade", 
    "getGradeValues", 
    "getProgressNumberType", 
    "setComponentTitle", 
    "setCurrentGrade", 
    "setGradeValues", 
    "setProgressNumberType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getGradeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setCurrentGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setGradeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setProgressNumberType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.dog_tags_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.attrgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.dog_tags.dog_tags_view.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.impl.lobby.dog_tags.dog_tags_view.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.dog_tags_view.defaultdict"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.getCurrentLocalServerTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.dog_tags_view.switchHangarOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ComponentPurpose._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._soundsOnExit (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onPlayVideo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__switchTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onEquip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedBackground (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__updateNotificationCounters (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._markComponentAsViewed (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onBack (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getSelectedTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onNewComponentHover (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onUpdateSelectedDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onInfoButtonClicked (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.selectedEngraving (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.highlightComponent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.setSelectedToEquippedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onTabSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__isAnimatedDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__getComponentTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView.getCurrentDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsView._DogTagsView__onOnboardingCloseClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltip - **INHERITS** -> gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **INHERITS** -> gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger - **INHERITS** -> uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.logClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingTriumphCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.equippedDogTag (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingSkillCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsAnimatedDogTagSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setBackgroundGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingDedicationCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setOnboardingEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsAnimatedDogTagSelected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingSkillCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEquippedDogTagType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setEngravingGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getIsTopView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewBackgroundComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setTab (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getEngravingGridType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getBackgroundGridType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewEngravingTriumphCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.getNewBackgroundComponentCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setNewEngravingDedicationCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewModel.setIsTopView (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltip - **INHERITS** -> gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.setComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.TriumphTooltipModel.getGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getCurrentGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.setComponentTitle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DedicationTooltipModel.getGradeValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsViewKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthNames (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getCurrentMonth (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthlyValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getHighlightedIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setMonthlyValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setProgressNumberType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.getMonthNames (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setCurrentMonth (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltipModel.setHighlightedIndex (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleSynchNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.isSynchronized (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSetting (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.setProgressDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onGetCacheResponse (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__handleResetNotifications (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getCache (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnlockedComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCustomizableComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.unlockAllComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.equipDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDisplayableDTForComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getDogTagComponentForAccount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updateSettings (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.synchronize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.updatePlayerDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getSkillData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper._makeDisplayableDT (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.getUnseenCoupledComps (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagsAccountHelper.lockComponentsDev (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.GradesTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._getMonthRes (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.dog_tags_view.ThreeMonthsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.dog_tags_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)