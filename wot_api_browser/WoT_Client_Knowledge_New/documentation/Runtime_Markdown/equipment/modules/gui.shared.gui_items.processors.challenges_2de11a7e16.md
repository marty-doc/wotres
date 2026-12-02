# gui.shared.gui_items.processors.challenges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.challenges
- **Objects:** 117
- **Updated:** 2026-12-02 11:16:48

## Objects

### gui.shared.gui_items.processors.challenges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/challenges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ActivateChallengeProcessor", 
    "BigWorld", 
    "IChallengesController", 
    "MessageConfirmator", 
    "Money", 
    "NotificationPriorityLevel", 
    "Processor", 
    "R", 
    "RestartChallengeProcessor", 
    "SurrenderChallengeProcessor", 
    "SystemMessages", 
    "TimeFormatter", 
    "_ChallengesActionConfirmator", 
    "_ChallengesProcessor", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getServerUTCTime", 
    "makeError", 
    "makeLocalServerTime", 
    "makeSuccess", 
    "partial"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ActivateChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Graphics and Rendering

### gui.shared.gui_items.processors.challenges.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.IChallengesController"
}

**Additional Topics:** Platform and System Integration, Entities and Components, User Interface, Resources and Configuration

### gui.shared.gui_items.processors.challenges.MessageConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.MessageConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.MessageConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.challenges.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.challenges.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.challenges.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.challenges.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.gui_items.processors.challenges.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.challenges.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.challenges.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.challenges.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RestartChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.RestartChallengeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SurrenderChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Graphics and Rendering

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Graphics and Rendering

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Graphics and Rendering

### gui.shared.gui_items.processors.challenges.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges.TimeFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator._gfMakeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_challengesCtrl", 
    "_errorHandler", 
    "_getMessageKey", 
    "_makeError"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges._ChallengesProcessor._makeError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.challenges.partial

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

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.challenges.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor._makeError (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges._ChallengesActionConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.RestartChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.challenges.MessageConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.MessageConfirmator - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.IChallengesController.systemConfig (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.IChallengesController.isEnabled (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.IChallengesController - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.IChallengesController.getChallenge (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.SurrenderChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.ActivateChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.TimeFormatter - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.get (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.challenges.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.items (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges.Money - **DECLARES_METHOD** -> gui.shared.gui_items.processors.challenges.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.processors.challenges - **IMPORTS** -> BigWorld (Runtime module namespace reference)