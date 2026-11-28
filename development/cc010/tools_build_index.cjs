// Regenerates evidence/combo_index.json from the Atomic catalog (read-only over the catalog).
const fs = require("fs"), path = require("path"), crypto = require("crypto"), K = require("./shared/combo.js");
const cat = path.join(__dirname, "../combat_slice/catalog.json"), raw = fs.readFileSync(cat);
const ix = K.buildIndex(JSON.parse(raw), { path: "development/combat_slice/catalog.json", sha256: crypto.createHash("sha256").update(raw).digest("hex") });
if (require.main === module) { fs.mkdirSync(path.join(__dirname, "evidence"), { recursive: true }); fs.writeFileSync(path.join(__dirname, "evidence/combo_index.json"), JSON.stringify(ix, null, 1) + "\n");
  console.log(JSON.stringify({ edges: ix.edges.length, counts: ix.relation_counts, missing: ix.relations_without_structured_basis, unsupported: ix.unsupported_effects.map((u) => u.profile) })); }
module.exports = { index: ix };
