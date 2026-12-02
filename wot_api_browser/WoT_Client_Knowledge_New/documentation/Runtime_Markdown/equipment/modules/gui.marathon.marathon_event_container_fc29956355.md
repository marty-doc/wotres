# gui.marathon.marathon_event_container

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon.marathon_event_container
- **Objects:** 121
- **Updated:** 2026-12-02 11:14:37

## Objects

### gui.marathon.marathon_event_container

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/marathon_event_container.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AWARD_TOKENS_FORMAT", 
    "Group", 
    "MISSION_TAB_FORMAT", 
    "MarathonEventContainer", 
    "MarathonState", 
    "QUESTS", 
    "Quest", 
    "R_TITLE_TOOLTIP", 
    "TOKEN_COUNT_INDEX", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "URLMacros", 
    "ZERO_TIME", 
    "cached_property", 
    "makeVehicleTypeCompDescrByName", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.AWARD_TOKENS_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "getGroupContent", 
    "getGroupEvents", 
    "getLinkedAction", 
    "getMainQuest", 
    "getUserName", 
    "isMapsTrainingQuest", 
    "isMarathon", 
    "isPremium", 
    "isRegularQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.getGroupContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.getGroupEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.getLinkedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.getMainQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Group.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.isMapsTrainingQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Group.isMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.Group.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.marathon.marathon_event_container.Group.isRegularQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalCheckers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Group"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.MISSION_TAB_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MISSIONS_TAB_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.MarathonEventContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "_override", 
    "getGroupStartFinishTime", 
    "getGroupTimeInterval", 
    "getQuestStartFinishTime", 
    "getQuestTimeInterval", 
    "getTimeFromGroupStart", 
    "setGroup", 
    "setPostRewardObtained", 
    "setQuest", 
    "setRewardObtained", 
    "setState", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer._override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer.getGroupStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer.getGroupTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer.getQuestStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.MarathonEventContainer.getQuestTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.MarathonEventContainer.getTimeFromGroupStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonEventContainer.setPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_container.MarathonEventContainer.setQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests, currentStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.MarathonEventContainer.setRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_container.MarathonEventContainer.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.MarathonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.QUESTS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.QUESTS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.QUESTS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.QUESTS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.QUESTS"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Python API and Object Model

### gui.marathon.marathon_event_container.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.marathon.marathon_event_container.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Vehicles

### gui.marathon.marathon_event_container.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_container.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.Quest"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.R_TITLE_TOOLTIP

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_container.TOKEN_COUNT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_container.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_container.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.marathon.marathon_event_container.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.TOOLTIPS"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### gui.marathon.marathon_event_container.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_container.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.ZERO_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event_container.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

## Relationships

- gui.marathon.marathon_event_container.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.level (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.isPremium (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.getGroupContent (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.isMapsTrainingQuest (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.isRegularQuest (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.getGroupEvents (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.getLinkedAction (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.isMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.getMainQuest (Runtime class dictionary)
- gui.marathon.marathon_event_container.Group - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Group.getUserName (Runtime class dictionary)
- gui.marathon.marathon_event_container.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container.MarathonEventContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.getGroupStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.setGroup (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer._initialize (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.setRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.getTimeFromGroupStart (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer._override (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.setPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.getQuestTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.getQuestStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.getGroupTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.setQuest (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.MarathonEventContainer.setState (Runtime class dictionary)
- gui.marathon.marathon_event_container.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container.QUESTS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.marathon.marathon_event_container.QUESTS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.marathon.marathon_event_container.QUESTS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.QUESTS.getBonusName (Runtime class dictionary)
- gui.marathon.marathon_event_container.QUESTS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.QUESTS.getActionDescription (Runtime class dictionary)
- gui.marathon.marathon_event_container.QUESTS - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.marathon.marathon_event_container.MarathonState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_event_container.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.isCompleted (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getCompensation (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.setParentsName (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getParentsName (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getChildren (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.setParents (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.postBattleInfo (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_container.Quest.linkedActions (Runtime property descriptor)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest._bonusDecorator (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.shouldBeShown (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.isCompensationPossible (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest._checkConditions (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getParents (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getGroupType (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getProgressData (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.showMissionAction (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.hasBonusType (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getBonusCount (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getUserType (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getConditionsDescription (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.setChildren (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.isAvailable (Runtime class dictionary)
- gui.marathon.marathon_event_container.Quest - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.Quest.getRawBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_container.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.marathon.marathon_event_container.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_container.URLMacros - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.URLMacros.parse (Runtime class dictionary)
- gui.marathon.marathon_event_container.URLMacros - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.URLMacros.clear (Runtime class dictionary)
- gui.marathon.marathon_event_container.URLMacros - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.marathon.marathon_event_container.URLMacros - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.URLMacros.hasMarcos (Runtime class dictionary)
- gui.marathon.marathon_event_container.URLMacros - **DECLARES_METHOD** -> gui.marathon.marathon_event_container.URLMacros._replace (Runtime class dictionary)