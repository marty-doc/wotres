# gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip
- **Objects:** 98
- **Updated:** 2026-12-02 11:11:52

## Objects

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/catalog_animated_dog_tag_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CatalogAnimatedDogTagTooltip", 
    "CatalogAnimatedDogTagTooltipModel", 
    "DogTagComposerLobby", 
    "DogTagKeys", 
    "DogTagsTooltipLogger", 
    "DogTagsViewKeys", 
    "IAchievementsController", 
    "R", 
    "SteppedAchievement", 
    "ViewImpl", 
    "ViewSettings", 
    "componentConfig", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CatalogAnimatedDogTagTooltip__achievementsController", 
    "_CatalogAnimatedDogTagTooltip__backgroundId", 
    "_CatalogAnimatedDogTagTooltip__composer", 
    "_CatalogAnimatedDogTagTooltip__dogTagsHelper", 
    "_CatalogAnimatedDogTagTooltip__engravingId", 
    "_CatalogAnimatedDogTagTooltip__getRequiredAchievement", 
    "_CatalogAnimatedDogTagTooltip__uiLogger", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "getLogInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip.getLogInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "equippedDogTag", 
    "getEquippedDogTagType", 
    "getItemsLeft", 
    "getRequiredItemsCount", 
    "getStage", 
    "setItemsLeft", 
    "setRequiredItemsCount", 
    "setStage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.equippedDogTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getEquippedDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getItemsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getRequiredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setItemsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setRequiredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby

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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compId, grade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._createSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, unlockedIds, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillComponentModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components, itemsArray, unlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillSectionArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, components, unlockedComponents, sectionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getCorrespondingCompModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewModel, comp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getSortedKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getVisibleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (unlockedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.getSelectedDogTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.isDogTagEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.updateComponentModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANIMATION_TOOLTIP", 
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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_currentViewKey", 
    "_parentViewKey", 
    "reset", 
    "viewClosed", 
    "viewOpened"
  ], 
  "bases": [
    "uilogging.dog_tags.logger.DogTagsMetricsLoger"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.viewClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.viewOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys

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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getAchievementByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.R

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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getFakeAchievementForStage"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement.getChildsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement.getFakeAchievementForStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl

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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings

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

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.componentConfig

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

## Relationships

- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **INHERITS** -> gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip.getLogInfo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._onLoaded (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltip._CatalogAnimatedDogTagTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsViewKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger - **INHERITS** -> uilogging.dog_tags.logger.DogTagsMetricsLoger (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.reset (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.viewClosed (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.DogTagsTooltipLogger.viewOpened (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getEquippedDogTagType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setItemsLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setStage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getItemsLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.equippedDogTag (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getStage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.getRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.CatalogAnimatedDogTagTooltipModel.setRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement - **INHERITS** -> advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement.getChildsIterator (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.SteppedAchievement.getFakeAchievementForStage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip - **IMPORTS** -> BigWorld (Runtime module namespace reference)