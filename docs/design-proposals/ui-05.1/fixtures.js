"use strict";

window.ThresholdStudy = (() => {
  const quotes = [
    "Wick, what do you know about Silo Three? Who sealed it, and when?",
    "Why would the Warden lock people out of the Grange tonight?",
    "You’re doing fine. Stay close to me.",
    "Easy. Keep the light steady.",
    "Whatever’s in there, we’re not leaving it locked up in the dark."
  ];
  const step = (kind, title, target="", note="", status="") => ({kind,title,target,note,status});
  const inspect = step("Assess","Inspect the welding equipment","Welding cart","Up close · Investigation");
  const move = step("Movement","Go to the welding cart","Left-hand silo","35 ft in this fixture");
  const talk = step("Speech","Ask Wick about Silo Three","Wick",quotes[0]);
  const handle = step("Object","Holster the blaster pistol","Aero’s equipment","Frees the left hand");
  const sense = step("Capability","Reach out through the Force","Nearby surroundings","Published Force Sense option");
  const open = step("Action","Open the shed door","Shed door","Requires the chain cut and a free hand");
  const sequence = (name,items) => ({name,items});
  const commentary = "Keep the lantern low until we can see inside.";
  const scenarios = {
    dialogue:{label:"One dialogue response",intent:quotes[0],groups:[sequence("Speak to Wick",[talk])]},
    object:{label:"One contextual action",intent:"I look over the welding cart while I’m beside it.",groups:[sequence("Inspect the cart",[inspect])],place:"At the welding cart"},
    interpreted:{label:"Multiple proposed actions",intent:"Ask Wick about Silo Three, go to the cart, then inspect the equipment.",groups:[sequence("Check the cart",[talk,move,inspect])]},
    complex:{label:"Four sequences · mixed activities",intent:"Put away the blaster, ask Wick about Silo Three, and see what’s on the cart. Bring it back to the shed. Get the lantern ready before I open the door.",
      groups:[
        sequence("Preparation and investigation",[handle,talk,move,inspect,
          step("Own words","Secure the torch and bottles","Handcart","Load the torch and both gas bottles onto the handcart and strap them down. GM adjudicates."),
          step("Action","Push the loaded handcart","Handcart","Torch and bottles strapped on")]),
        sequence("Return to the barn",[step("Movement","Return to the shed door","Shed door"),
          step("Speech","Ask about the lockout","Wick",quotes[1])]),
        sequence("Open the barn",[step("Speech","Ask Wick to get the lantern ready","Wick","Wick, get the lantern ready.\nWhen the door opens, shine it inside, low and steady."),
          step("Action","Cut the shed’s chain","Shed door","Blade must be lit. Sparks can be seen and heard."),
          open,step("Object","Draw the blaster pistol","Aero’s equipment")]),
        sequence("Prepare to enter",[step("Action","Signal Wick to stay close","Wick","A look and a gesture"),sense,
          step("Action","Prepare to step inside","Open doorway")])
      ]},
    revision:{label:"Plan requiring revision",intent:"Inspect the welding equipment from here.",groups:[
      sequence("Investigate",[step("Assess","Inspect the welding equipment","Welding cart","Move to the cart first. It is 35 ft away in this fixture.","Needs revision")])
    ]},
    conditional:{label:"Conditional plan",intent:"Ask Wick whether something is trapped inside. If he confirms it, do none of this and stop. Otherwise stop and ask me before I open the shed.",groups:[
      sequence("Confirm what Wick knows",[talk,{kind:"Decision",title:"If Wick confirms something is trapped inside",cases:[
        ["If Wick confirms it","Do none of this. Stop and ask me."],
        ["Otherwise","Stop and ask me before opening the shed."]
      ],status:"Conditional"}])
    ]}
  };
  const proposals = [
    {...talk,status:"Available"}, {...move,status:"Selected"},
    step("Action","Inspect the welding equipment","Welding cart","Move to the cart first.","Needs revision"),
    step("Object","Draw the blaster pistol","Aero’s equipment","This fixture already has the blaster drawn.","Unavailable"),
    step("Decision","Wait for Wick’s answer","Observable information","Only proceed if he confirms it. Otherwise stop and ask.","Conditional")
  ];
  const opportunities = [
    step("Inspect","Look over the welding equipment","Welding cart","Up close · Investigation"),
    step("Handle","Let go of the handcart","Handcart","Available where this fixture has a hand on the cart"),
    step("Assess","Study the sealed door","Silo Three","Published scene action"),
    move,talk,sense
  ];
  const modes = {
    reading:"Ordinary narrative", dialogue:"Dialogue choices", context:"Scene opportunities", writing:"Freeform intention",
    proposals:"Proposed actions", sequencer:"Turn Sequencer", review:"Turn Plan Review", revision:"Needs revision",
    approval:"Requested GM review", submitted:"Submitted", syncing:"Synchronizing", return:"Return to narrative"
  };
  const core = {
    reading:["Write","review","Write your intent","active"],
    dialogue:["Review","review","Review a draft reply","active"],
    context:["Choose","target","Review scene opportunities","active"],
    writing:["Review","review","Review your words","active"],
    proposals:["Build","review","Open the selected steps","active"],
    sequencer:["Review","review","Review the ordered plan","active"],
    review:["Submit","submit","Submit Plan","active"],
    revision:["Revise","review","Revise the affected step","active"],
    approval:["Approve","confirmed","Approve this plan","active"],
    submitted:["Wait","review","Submitted · waiting for the GM","quiet"],
    syncing:["Sync","review","Resolution saved · publication pending","quiet"],
    return:["Done","confirmed","Committed · return to narrative","quiet"],
    roll:["Roll","roll","Engine-authorized roll · combat slice","active"],
    end:["End Turn","submit","Combat verdict · Submit and end turn","active"],
    combatSubmit:["Submit","submit","Combat verdict · Submit plan, turn continues","active"]
  };
  return {quotes,scenarios,proposals,opportunities,modes,core,commentary};
})();
