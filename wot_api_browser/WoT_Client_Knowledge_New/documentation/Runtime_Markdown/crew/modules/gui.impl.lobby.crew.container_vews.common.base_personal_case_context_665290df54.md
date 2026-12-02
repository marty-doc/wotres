# gui.impl.lobby.crew.container_vews.common.base_personal_case_context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.common.base_personal_case_context
- **Objects:** 75
- **Updated:** 2026-12-02 11:11:16

## Objects

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "Currency", 
    "ISpecialSoundCtrl", 
    "ItemPrice", 
    "Money", 
    "TankmanContext", 
    "dependency", 
    "getSpecialVoiceTag", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.getSpecialVoiceTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman, specialSoundCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal (Runtime class dictionary)