# HolidayOpsPersonality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/HolidayOpsPersonality
- **Objects:** 77
- **Updated:** 2026-12-02 10:56:54

## Objects

### HolidayOpsPersonality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/HolidayOpsPersonality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "CELEBRITY_QUEST_GROUP", 
    "CelebrityQuestBuilder", 
    "CurrentHOConstants", 
    "PetPromoInfoPresenter", 
    "R", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "VignettePresenter", 
    "YEARS_INFO", 
    "_logger", 
    "absolute_import", 
    "addBattleProgressCategory", 
    "addBonusMerger", 
    "addBonusReaders", 
    "fini", 
    "g_systemEvents", 
    "gui_ho_constants", 
    "ho_constants", 
    "init", 
    "initScaleformGuiTypes", 
    "isCelebrityQuest", 
    "logging", 
    "mergeToys", 
    "partial", 
    "preInit", 
    "readBonusHOToy", 
    "registerC11nMessageLockAliases", 
    "registerDynamicPetPromoInfoPresenters", 
    "registerDynamicRandomHangarPresenters", 
    "registerFinancialPackers", 
    "registerHOBonusPackers", 
    "registerHOFormatters", 
    "registerHOLobby", 
    "registerHONotifications", 
    "registerHOReplayRecordMap", 
    "registerHoPbsProgressionPresenter", 
    "registerHolidayBanner", 
    "registerHolidayOpsAwardControllers", 
    "registerHolidayOpsBattleRepo", 
    "registerHolidayOpsBonuses", 
    "registerHolidayOpsControllers", 
    "registerHolidayOpsSMTypes", 
    "registerHolidayOpsScaleform", 
    "registerHolidayOpsTextFormatters", 
    "registerHolidayOpsTypes", 
    "registerHolidayOpsUtilWebAPI", 
    "registerLootBoxInfoPage", 
    "registerLootBoxMainView", 
    "registerQuestBuilder", 
    "registerShopBuyGold", 
    "registerSpecialQuestsCheckers", 
    "registerUmgPresenters", 
    "start"
  ]
}

### HolidayOpsPersonality.CELEBRITY_QUEST_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HOCelebrityQuest

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.CelebrityQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.CelebrityQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder"
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.CelebrityQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder"
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HolidayOpsPersonality.PetPromoInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetPromoInfoPresenter__fillModel", 
    "_PetPromoInfoPresenter__hoController", 
    "_PetPromoInfoPresenter__isEqualIDs", 
    "_PetPromoInfoPresenter__onChallengeSelect", 
    "_PetPromoInfoPresenter__onPurchase", 
    "_PetPromoInfoPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

**Additional Topics:** Store and Purchases

### HolidayOpsPersonality.PetPromoInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

**Additional Topics:** Events and Handlers

### HolidayOpsPersonality.PetPromoInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter.getPathToPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

**Additional Topics:** File System and Packages

### HolidayOpsPersonality.PetPromoInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### HolidayOpsPersonality.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### HolidayOpsPersonality.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VIEW_ALIAS"
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.VignettePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VignettePresenter__fillModel", 
    "_VignettePresenter__hoController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### HolidayOpsPersonality.VignettePresenter._VignettePresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

**Additional Topics:** Battle Modes and Scenarios

### HolidayOpsPersonality.VignettePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

**Additional Topics:** Events and Handlers

### HolidayOpsPersonality.VignettePresenter._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter.getPathToPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

**Additional Topics:** File System and Packages

### HolidayOpsPersonality.VignettePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### HolidayOpsPersonality.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HolidayOpsPersonality.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### HolidayOpsPersonality.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### HolidayOpsPersonality.addBattleProgressCategory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleProgressCategory, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### HolidayOpsPersonality.addBonusMerger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusMergers, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.addBonusReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusReaders, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.g_systemEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### HolidayOpsPersonality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.initScaleformGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.isCelebrityQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.mergeToys

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HolidayOpsPersonality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.readBonusHOToy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, name, section, eventType, year, checkLimit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerC11nMessageLockAliases

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerDynamicPetPromoInfoPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerDynamicRandomHangarPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### HolidayOpsPersonality.registerFinancialPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHOBonusPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHOFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHOLobby

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHONotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### HolidayOpsPersonality.registerHOReplayRecordMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording

### HolidayOpsPersonality.registerHoPbsProgressionPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### HolidayOpsPersonality.registerHolidayBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsAwardControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### HolidayOpsPersonality.registerHolidayOpsBattleRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### HolidayOpsPersonality.registerHolidayOpsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### HolidayOpsPersonality.registerHolidayOpsSMTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsScaleform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.registerHolidayOpsTextFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### HolidayOpsPersonality.registerHolidayOpsTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsUtilWebAPI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerLootBoxInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.registerLootBoxMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### HolidayOpsPersonality.registerQuestBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questBuilder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.registerShopBuyGold

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### HolidayOpsPersonality.registerSpecialQuestsCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, checker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### HolidayOpsPersonality.registerUmgPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### HolidayOpsPersonality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- HolidayOpsPersonality.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality.VignettePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.VignettePresenter._VignettePresenter__fillModel (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.VignettePresenter._onLoading (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_PROPERTY** -> HolidayOpsPersonality.VignettePresenter.viewModel (Runtime property descriptor)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.VignettePresenter.getPathToPlugin (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.VignettePresenter._getEvents (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.VignettePresenter._onLoaded (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.YearType (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO - **DECLARES_METHOD** -> HolidayOpsPersonality.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- HolidayOpsPersonality - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- HolidayOpsPersonality - **IMPORTS** -> holiday_ops_common.ho_constants (Runtime module namespace reference)
- HolidayOpsPersonality.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- HolidayOpsPersonality.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- HolidayOpsPersonality.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- HolidayOpsPersonality.VIEW_ALIAS - **DECLARES_METHOD** -> HolidayOpsPersonality.VIEW_ALIAS._const_type (Runtime class dictionary)
- HolidayOpsPersonality - **IMPORTS** -> logging (Runtime module namespace reference)
- HolidayOpsPersonality.PetPromoInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_PROPERTY** -> HolidayOpsPersonality.PetPromoInfoPresenter.viewModel (Runtime property descriptor)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._onLoading (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter.getPathToPlugin (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._getEvents (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter - **DECLARES_METHOD** -> HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect (Runtime class dictionary)
- HolidayOpsPersonality - **EXPOSES_RUNTIME_INSTANCE** -> system_events.SystemEvents (Instance found in module global namespace)
- HolidayOpsPersonality - **IMPORTS** -> holiday_ops.gui.ho_constants (Runtime module namespace reference)
- HolidayOpsPersonality.CelebrityQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- HolidayOpsPersonality.CelebrityQuestBuilder - **DECLARES_METHOD** -> HolidayOpsPersonality.CelebrityQuestBuilder.buildQuest (Runtime class dictionary)
- HolidayOpsPersonality.CelebrityQuestBuilder - **DECLARES_METHOD** -> HolidayOpsPersonality.CelebrityQuestBuilder.isSuitableQuest (Runtime class dictionary)