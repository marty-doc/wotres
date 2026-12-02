# gui.shared.gui_items.processors.veh_post_progression

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.veh_post_progression
- **Objects:** 71
- **Updated:** 2026-12-02 11:16:54

## Objects

### gui.shared.gui_items.processors.veh_post_progression

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/veh_post_progression.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChangeVehicleSetupEquipments", 
    "DiscardPairsProcessor", 
    "EXT_MONEY_ZERO", 
    "FEATURE_BY_GROUP_ID", 
    "PostProgressionProcessor", 
    "Processor", 
    "PurchasePairProcessor", 
    "PurchaseStepsProcessor", 
    "PurchaseVehSkillTreeStepsProcessor", 
    "R", 
    "SM_TYPE", 
    "SetEquipmentSlotTypeProcessor", 
    "Sounds", 
    "SwitchPrebattleAmmoPanelAvailability", 
    "absolute_import", 
    "backport", 
    "getFullXPFromXPPrice", 
    "makeBuyPairMsg", 
    "makeChangeSlotCategoryMsg", 
    "makeDiscardPairsMsg", 
    "makeModificationErrorMsg", 
    "makePurchasePerksMsg", 
    "makePurchaseStepsMsg", 
    "makeSetSlotCategoryMsg", 
    "makeSuccess", 
    "playSound", 
    "plugins", 
    "pushMessage", 
    "showResearchConfirmDialog", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, User Interface

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChangeVehicleSetupEquipments__groupID", 
    "_ChangeVehicleSetupEquipments__layoutIdx", 
    "_request", 
    "_skipRentalIsOver"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DiscardPairsProcessor__modIDs", 
    "_DiscardPairsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.EXT_MONEY_ZERO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IS_GAMEFACE_SUPPORTED", 
    "_PostProgressionProcessor__setupPlugins", 
    "_getVehicle", 
    "_skipRentalIsOver", 
    "_vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Security and Validation

### gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchasePairProcessor__discardMod", 
    "_PurchasePairProcessor__modID", 
    "_PurchasePairProcessor__stepID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PurchaseStepsProcessor__getPrice", 
    "_PurchaseStepsProcessor__price", 
    "_PurchaseStepsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PurchaseVehSkillTreeStepsProcessor__getPrice", 
    "_PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText", 
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Crew and Skills, Progression and Economy, User Interface, Localization and Text

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SetEquipmentSlotTypeProcessor__isChange", 
    "_SetEquipmentSlotTypeProcessor__slotID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailability__enabled", 
    "_SwitchPrebattleAmmoPanelAvailability__groupID", 
    "_SwitchPrebattleAmmoPanelAvailability__vehName", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Missions and Objectives

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Platform and System Integration

### gui.shared.gui_items.processors.veh_post_progression.getFullXPFromXPPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (balance, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makeBuyPairMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepID, modID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makeChangeSlotCategoryMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slot, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makeDiscardPairsMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, modifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makeModificationErrorMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgKey=ResAccessor(resId=111268, path=R.strings.system_messages.vehiclePostProgression.)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makePurchasePerksMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepIDs, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makePurchaseStepsMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, stepIDs, price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.shared.gui_items.processors.veh_post_progression.makeSetSlotCategoryMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.pushMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.shared.gui_items.processors.veh_post_progression.showResearchConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression - **EXPOSES_RUNTIME_INSTANCE** -> gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.processors.veh_post_progression - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments - **INHERITS** -> gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments - **DECLARES_METHOD** -> gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression.Sounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression - **IMPORTS** -> BigWorld (Runtime module namespace reference)