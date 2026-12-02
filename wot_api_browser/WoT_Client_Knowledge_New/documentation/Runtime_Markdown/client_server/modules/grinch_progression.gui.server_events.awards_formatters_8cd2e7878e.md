# grinch_progression.gui.server_events.awards_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch_progression.gui.server_events.awards_formatters
- **Objects:** 58
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.server_events.awards_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/server_events/awards_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "GRINCH_MISSION_UNLOCK_TOKEN", 
    "GRINCH_TOKEN_STYLES", 
    "GrinchTokenFormatter", 
    "IGrinchProgressionController", 
    "TokenBonusFormatter", 
    "TokenComplex", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.GRINCH_MISSION_UNLOCK_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch:token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GrinchTokenFormatter__gpController", 
    "_formatComplexToken", 
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, complexToken, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, token, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenComplex

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TokenComplex(isDisplayable, styleID, webID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDisplayable", 
    "styleID", 
    "webID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TokenComplex object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TokenComplex object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.isDisplayable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.webID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter - **INHERITS** -> gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._formatComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._getFormattedBonus (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex._make (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex.webID (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex._replace (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex.isDisplayable (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex._asdict (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.TokenComplex.styleID (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.server_events.awards_formatters - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **INHERITS** -> gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter - **DECLARES_METHOD** -> grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)