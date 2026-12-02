# LSTeamInfoVoiceChatComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/LSTeamInfoVoiceChatComponent
- **Objects:** 31
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSTeamInfoVoiceChatComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSTeamInfoVoiceChatComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "LSKeys", 
    "LSTeamInfoVoiceChatComponent", 
    "REQUEST_COOLDOWN", 
    "VOIP", 
    "absolute_import", 
    "avatar_getter", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSTeamInfoVoiceChatComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSTeamInfoVoiceChatComponent.LSKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSKeys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSKeys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSKeys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSKeys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSKeys"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel", 
    "_LSTeamInfoVoiceChatComponent__onJoinedVoipChannel", 
    "_LSTeamInfoVoiceChatComponent__onLeftVoipChannel", 
    "_LSTeamInfoVoiceChatComponent__updateVivoxPresence", 
    "_LSTeamInfoVoiceChatComponent__updateVoipConnection", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_teamVivoxChannel"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onJoinedVoipChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onLeftVoipChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVivoxPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVoipConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.set_teamVivoxChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### LSTeamInfoVoiceChatComponent.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onJoinedVoipChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onLeftVoipChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVoipConnection (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.onDestroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVivoxPresence (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.set_teamVivoxChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent - **IMPORTS** -> VOIP (Runtime module namespace reference)
- LSTeamInfoVoiceChatComponent.LSKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.LSKeys - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSKeys._member_type_ (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSKeys - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSKeys.getSortingKeys (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSKeys - **DECLARES_METHOD** -> LSTeamInfoVoiceChatComponent.LSKeys.getKeys (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)