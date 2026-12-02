# resource_well.messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.messenger
- **Objects:** 11
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/messenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ResourceWellNoVehiclesFormatter", 
    "ResourceWellRewardFormatter", 
    "_SM_TYPE", 
    "absolute_import", 
    "formatters", 
    "registerMessengerServerFormatter", 
    "registerResourceWellMessengerFormatter"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### resource_well.messenger.ResourceWellNoVehiclesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResourceWellNoVehiclesFormatter__BUTTON_TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__R_MESSAGES", 
    "_ResourceWellNoVehiclesFormatter__TEMPLATE", 
    "_ResourceWellNoVehiclesFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.ResourceWellNoVehiclesFormatter._ResourceWellNoVehiclesFormatter__R_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellNoVehiclesFormatter"
}

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.ResourceWellNoVehiclesFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellNoVehiclesFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Vehicles

### resource_well.messenger.ResourceWellRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResourceWellRewardFormatter__R_MESSAGES", 
    "_ResourceWellRewardFormatter__TEMPLATE", 
    "_ResourceWellRewardFormatter__getAdditionalMessage", 
    "_ResourceWellRewardFormatter__getMainMessage", 
    "_ResourceWellRewardFormatter__resourceWell", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__R_MESSAGES

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter"
}

**Additional Topics:** XML and Game Configuration, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.ResourceWellRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.messenger.ResourceWellRewardFormatter"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.messenger.registerMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### resource_well.messenger.registerResourceWellMessengerFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

## Relationships

- resource_well.messenger.ResourceWellNoVehiclesFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.ResourceWellNoVehiclesFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellNoVehiclesFormatter._ResourceWellNoVehiclesFormatter__R_MESSAGES (Runtime class dictionary)
- resource_well.messenger.ResourceWellNoVehiclesFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellNoVehiclesFormatter.format (Runtime class dictionary)
- resource_well.messenger - **IMPORTS** -> resource_well.messenger.formatters (Runtime module namespace reference)
- resource_well.messenger.ResourceWellRewardFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- resource_well.messenger.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__R_MESSAGES (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellRewardFormatter.format (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getAdditionalMessage (Runtime class dictionary)
- resource_well.messenger.ResourceWellRewardFormatter - **DECLARES_METHOD** -> resource_well.messenger.ResourceWellRewardFormatter._ResourceWellRewardFormatter__getMainMessage (Runtime class dictionary)