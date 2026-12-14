// Player-visible fields from pinned CC-011 review fixtures. See workflow.md.
window.WorkspaceFixture = {
  "source": "3a0f0ec50250a524d1ade1417b0ade7ab69d4f6c",
  "actor": "Aero",
  "position": "at the shed door",
  "resources": {
    "force_points": 3
  },
  "labels": {
    "saber_ignited": "an ignited lightsaber",
    "blaster_drawn": "a drawn blaster pistol",
    "chain_cut": "the chain cut",
    "door_open": "the shed door open",
    "cart_in_hand": "the handcart in hand"
  },
  "notes": [
    "You are at the chained door of the dig crew's shed, blade lit in your right hand, blaster in your left. Wick is at your shoulder with the lantern.",
    "Blade and lantern light reach about 10-20 ft; past that it is dark. You have no darkvision.",
    "Cutting or forcing the chain will make light and noise."
  ],
  "plan": {
    "sequences": [
      {
        "label": "Preparation and investigation"
      },
      {
        "label": "Return to the barn"
      },
      {
        "label": "Open the barn"
      },
      {
        "label": "Prepare to enter"
      }
    ],
    "steps": [
      {
        "id": "s1",
        "seq": 0,
        "type": "object",
        "option": "holster_blaster"
      },
      {
        "id": "s2",
        "seq": 0,
        "type": "speech",
        "option": "d1"
      },
      {
        "id": "s3",
        "seq": 0,
        "type": "move",
        "option": "to_cart"
      },
      {
        "id": "s4",
        "seq": 0,
        "type": "action",
        "option": "inspect_cart",
        "target": null,
        "trigger": null
      },
      {
        "id": "s5",
        "seq": 0,
        "type": "free",
        "text": "Load the torch and both gas bottles onto the handcart and strap them down",
        "kind": "custom"
      },
      {
        "id": "s6",
        "seq": 0,
        "type": "action",
        "option": "push_cart",
        "target": null,
        "trigger": null
      },
      {
        "id": "s7",
        "seq": 1,
        "type": "move",
        "option": "to_shed_door"
      },
      {
        "id": "s8",
        "seq": 1,
        "type": "speech",
        "option": "d2"
      },
      {
        "id": "s9",
        "seq": 2,
        "type": "speech",
        "text": "Wick, get the lantern ready.\nWhen the door opens, shine it inside, low and steady."
      },
      {
        "id": "s10",
        "seq": 2,
        "type": "action",
        "option": "cut_chain",
        "target": null,
        "trigger": null
      },
      {
        "id": "s11",
        "seq": 2,
        "type": "action",
        "option": "open_door",
        "target": null,
        "trigger": null
      },
      {
        "id": "s12",
        "seq": 2,
        "type": "object",
        "option": "draw_blaster"
      },
      {
        "id": "s13",
        "seq": 3,
        "type": "action",
        "option": "signal_wick",
        "target": null,
        "trigger": null
      },
      {
        "id": "s14",
        "seq": 3,
        "type": "action",
        "option": "force_sense",
        "target": null,
        "trigger": null
      },
      {
        "id": "s15",
        "seq": 3,
        "type": "action",
        "option": "prepare_enter",
        "target": null,
        "trigger": null
      }
    ]
  },
  "dialogue": [
    {
      "id": "d1",
      "text": "Wick, what do you know about Silo Three? Who sealed it, and when?",
      "approach": "investigative",
      "extended": false
    },
    {
      "id": "d2",
      "text": "Why would the Warden lock people out of the Grange tonight?",
      "approach": "assertive",
      "extended": false
    },
    {
      "id": "d3",
      "text": "You're doing fine. Stay close to me.",
      "approach": "empathetic",
      "extended": false
    },
    {
      "id": "d4",
      "text": "Easy. Keep the light steady.",
      "approach": "calming",
      "extended": false
    },
    {
      "id": "d5",
      "text": "Whatever's in there, we're not leaving it locked up in the dark.",
      "approach": "defiant",
      "extended": false
    }
  ],
  "movement": [
    {
      "id": "hold",
      "label": "Stay at the shed door",
      "feet": 0
    },
    {
      "id": "to_cart",
      "label": "Over to the welding cart by the left-hand silo",
      "feet": 35,
      "ends_at": "at the welding cart"
    },
    {
      "id": "to_shed_door",
      "label": "Back to the shed door",
      "feet": 35,
      "ends_at": "at the shed door"
    },
    {
      "id": "to_silo_door",
      "label": "To the door of Silo Three",
      "feet": 30,
      "ends_at": "at Silo Three's door"
    }
  ],
  "options": [
    {
      "id": "inspect_cart",
      "label": "Inspect the welding equipment on the cart",
      "detail": "Intelligence (Investigation); up close",
      "at": "welding_cart"
    },
    {
      "id": "push_cart",
      "label": "Push the handcart (torch and bottles strapped on)",
      "detail": "it rolls on two wheels; one hand on the bar",
      "at": "welding_cart",
      "takes_hands": 1,
      "unless": [
        "cart_in_hand"
      ]
    },
    {
      "id": "cut_chain",
      "label": "Cut the shed's chain with the lightsaber",
      "detail": "the blade must be lit",
      "at": "shed_door",
      "requires": [
        "saber_ignited"
      ],
      "risk": "cutting metal throws sparks and light; it can be seen and heard from a distance"
    },
    {
      "id": "open_door",
      "label": "Open the shed door",
      "detail": "needs a free hand",
      "at": "shed_door",
      "requires": [
        "chain_cut"
      ],
      "risk": "you cannot see inside until it opens",
      "needs_hands": 1
    },
    {
      "id": "signal_wick",
      "label": "Signal Wick to stay close",
      "detail": "a look and a gesture; he is beside you"
    },
    {
      "id": "force_sense",
      "label": "Reach out through the Force to sense what is near",
      "detail": "Wisdom; from Aero's sheet"
    },
    {
      "id": "prepare_enter",
      "label": "Prepare to step inside the shed",
      "detail": "at the open doorway",
      "at": "shed_door",
      "requires": [
        "door_open"
      ]
    },
    {
      "id": "study_silo",
      "label": "Study the sealed door of Silo Three",
      "detail": "Intelligence (Investigation); about 30 ft back",
      "at_free": true
    },
    {
      "id": "search_dark",
      "label": "Search around by eye",
      "detail": "Wisdom (Perception); light reaches about 10-20 ft"
    }
  ],
  "objects": [
    {
      "id": "holster_blaster",
      "label": "Holster the blaster pistol",
      "requires": [
        "blaster_drawn"
      ],
      "frees_hand": "left"
    },
    {
      "id": "draw_blaster",
      "label": "Draw the blaster pistol",
      "unless": [
        "blaster_drawn"
      ],
      "takes_hands": 1
    },
    {
      "id": "release_cart",
      "label": "Let go of the handcart",
      "requires": [
        "cart_in_hand"
      ],
      "frees_item": "handcart"
    },
    {
      "id": "deactivate_saber",
      "label": "Deactivate the lightsaber",
      "requires": [
        "saber_ignited"
      ]
    }
  ],
  "visible": [
    {
      "id": "wick",
      "label": "Wick (at your shoulder, lantern raised)",
      "short": "Wick",
      "distance_ft": 5
    },
    {
      "id": "shed_door",
      "label": "The dig crew's shed door: chained, hasp and padlock",
      "short": "the shed door",
      "distance_ft": 0
    },
    {
      "id": "welding_cart",
      "label": "The welding cart against the left-hand silo: torch, hose, two waist-high gas bottles",
      "short": "the welding cart",
      "distance_ft": 35
    },
    {
      "id": "middle_silo",
      "label": "Silo Three: barred, seam welded",
      "short": "Silo Three",
      "distance_ft": 30
    },
    {
      "id": "grange",
      "label": "The Grange, down the lane, shutters lit",
      "short": "the Grange",
      "distance_ft": 280
    }
  ]
};
