# gui.shared.gui_items.processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors
- **Objects:** 63
- **Updated:** 2026-12-02 11:16:48

## Objects

### gui.shared.gui_items.processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "GroupedRequestProcessor", 
    "GroupedServerResponse", 
    "IItemsCache", 
    "ItemProcessor", 
    "Processor", 
    "ResultMsg", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "VehicleItemProcessor", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "battle_pass", 
    "blueprints_convert_sale", 
    "challenges", 
    "code2str", 
    "common", 
    "dependency", 
    "functools", 
    "goodies", 
    "i18n", 
    "logging", 
    "loot_boxes", 
    "makeError", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "messages", 
    "module", 
    "namedtuple", 
    "offers", 
    "player_satisfaction_rating", 
    "plugins", 
    "proc_plugs", 
    "quests", 
    "session_stats", 
    "tankman", 
    "typing", 
    "veh_post_progression", 
    "vehicle", 
    "zip"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.GroupedRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.GroupedRequestProcessor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.gui_items.processors.GroupedRequestProcessor._makeErrorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.GroupedRequestProcessor._makeSuccessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.GroupedRequestProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.GroupedRequestProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.GroupedServerResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedServerResponse"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.ItemProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor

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

### gui.shared.gui_items.processors.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ResultMsg(success, userMsg, sysMsgType, msgPriority, msgData, auxData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "auxData", 
    "msgData", 
    "msgPriority", 
    "success", 
    "sysMsgType", 
    "userMsg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ResultMsg object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ResultMsg object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.auxData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.msgData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.msgPriority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.success

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.sysMsgType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.ResultMsg.userMsg

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, Battle Logic, Client-Server Communication, User Interface

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface, Logging and Diagnostics

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.shared.gui_items.processors.VehicleItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.gui_items.processors.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.zip"
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.player_satisfaction_rating (Runtime module namespace reference)
- gui.shared.gui_items.processors.ResultMsg - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.sysMsgType (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_METHOD** -> gui.shared.gui_items.processors.ResultMsg._make (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.msgData (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_METHOD** -> gui.shared.gui_items.processors.ResultMsg._replace (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_METHOD** -> gui.shared.gui_items.processors.ResultMsg._asdict (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.msgPriority (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.auxData (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.userMsg (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.ResultMsg.success (Runtime property descriptor)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.session_stats (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.messages (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.vehicle (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.battle_pass (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.blueprints_convert_sale (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.shared.gui_items.processors.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.processors.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.processors.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.module (Runtime module namespace reference)
- gui.shared.gui_items.processors.ItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.ItemProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.gui_items.processors.VehicleItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.challenges (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.zip - **DECLARES_METHOD** -> gui.shared.gui_items.processors.zip.next (Runtime class dictionary)
- gui.shared.gui_items.processors - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.goodies (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.veh_post_progression (Runtime module namespace reference)
- gui.shared.gui_items.processors.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.offers (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.common (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.loot_boxes (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.processors - **IMPORTS** -> gui.shared.gui_items.processors.tankman (Runtime module namespace reference)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.GroupedServerResponse - **INHERITS** -> gui.shared.gui_items.processors.GroupedServerResponse (Runtime class __bases__)