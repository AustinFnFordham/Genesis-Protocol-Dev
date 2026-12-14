"use strict";

window.GenesisDatapadPolish = {
  coreCopy(state, choice) {
    const copy = {
      context: ["Review", "review", "View example proposals", "active"],
      writing: ["Review", "review", "Review proposed actions", "active"],
      proposals: ["Build", "review", "Build the example plan", "active"]
    };
    if (state === "dialogue") {
      return choice
        ? ["Draft", "review", "Open selected reply draft", "active"]
        : ["Write", "review", "Write your own reply", "active"];
    }
    return copy[state];
  },

  openReplyDraft(choice, input) {
    if (choice && !input.value) input.value = choice;
  },

  originalWords(value, fixture) {
    return value.trim() ? value : fixture;
  },

  kicker(view, example) {
    if (view === "review" && example !== "revision") return "Before Submit Plan";
  }
};
