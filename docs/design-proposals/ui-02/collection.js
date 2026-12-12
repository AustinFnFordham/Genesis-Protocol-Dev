const data = window.GenesisCollection;
const specs = new Map(data.components.map(spec => [spec.key, spec]));
const treatments = new Map(data.illumination.treatments.map(treatment => [treatment.id, treatment]));
const parts = { shadow:'Contact shadow', housing:'Housing', well:'Reading well', trim:'Rim and trim',
  emission:'Emitter mask', content:'Native content', state:'State treatment', boundary:'Visual or touch bounds' };
const batchNames = { A:'Command controls', B:'Utility controls', C:'Overlay housings', D:'Supporting overlays' };
const scenes = {
  approach: { title:'Watch-post approach', channel:'Scene', image:'room' },
  inspection: { title:'Signal coupler inspection', channel:'Inspection', image:'room' },
  journal: { title:'Field journal', channel:'Journal', image:'dusk' },
  confirmation: { title:'Discard draft confirmation', channel:'Plan review' }
};
const images = {
  room: { path:'scenes/current-room.webp', width:1448, height:1086,
    alt:'Amber lantern beside an open watch-post door' },
  dusk: { path:'scenes/watch-post-dusk.webp', width:1152, height:768,
    alt:'Watch post at dusk with an amber light outside and dark trees' }
};
Object.assign(actionPaths, {
  expand:'m5 9 7 7 7-7M7 5h10',
  pin:'m9 4 8 0-1 3v3l3 3v2H5v-2l3-3V7Zm3 11v5',
  info:'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16Zm0 7v5m0-8v.1',
  back:'M19 12H6m5-5-5 5 5 5',
  radio:'M12 11v8m-5 0h10m-8-9a4 4 0 0 1 6 0m-9-3a8 8 0 0 1 12 0'
});

const get = id => document.getElementById(id);
function element(tag, classes, content) {
  const node = document.createElement(tag);
  if (classes) node.className = classes;
  if (content) node.textContent = content;
  return node;
}
function link(href, label) {
  const anchor = element('a', '', label);
  anchor.href = href;
  return anchor;
}
const icon = name => actionIcon(name, 'u2-icon');
const controlStates = ['default','pressed','focused','selected','disabled','pending','confirmed','warning','destructive'];
const overlayStates = ['default','focused','pending','confirmed','warning'];
const stateGlyphs = { selected:'selected', pending:'pending', confirmed:'confirmed', warning:'warning', destructive:'warning', disabled:'disabled' };
const stateTreatment = { selected:'selected', disabled:'disabled', warning:'warning', destructive:'destructive' };
const titleCase = id => id[0].toUpperCase()+id.slice(1);

function sourceImage(spec, part) {
  const oldPart = { housing:'housing-b', trim:'rim' }[part] || part;
  const path = spec.reuse ? '../ui-01/proof/' + spec.reuse + '/' + oldPart : 'assets/' + spec.key + '/' + part;
  return 'image-set(url("' + path + '@2x.png") 2x,url("' + path + '@3x.png") 3x)';
}

function makeContent(spec, options, treatment) {
  const reading = element('span','u2-material');
  const name = options.label || spec.label;
  const detail = options.body ?? spec.body;
  const glyph = options.icon || spec.icon;
  if (spec.layout === 'icon') {
    reading.append(icon(glyph));
  } else if (spec.kind === 'control') {
    const pair = element('span','u2-action-pair');
    pair.append(icon(glyph), element('span','u2-label',name));
    if (spec.layout === 'toggle') {
      const row = element('span','u2-reading-line');
      const toggle = element('span','u2-toggle');
      const on = options.on ?? treatment === 'selected';
      toggle.dataset.on = String(on);
      toggle.setAttribute('aria-hidden','true');
      row.append(pair,toggle);
      reading.append(row,element('span','u2-meter-text',on ? 'Pinned' : 'Unpinned'));
    } else {
      reading.append(pair);
    }
  } else if (['inspection','dialog','confirmation'].includes(spec.layout)) {
    const header = element('span','u2-identity');
    const identity = element('span');
    identity.append(element('span','u2-meta',options.meta || { inspection:'Field instrument', dialog:'Datapad archive', confirmation:'Plan rehearsal' }[spec.layout]),
      element('h3','',name));
    header.append(identity);
    if (options.dismiss) header.append(renderAsset('close',{treatment:'dormant',label:'Close ' + name}));
    reading.append(header,element('p','u2-body',detail));
  } else {
    const flow = element('span','u2-flow');
    const title = element('span','u2-utility-title');
    title.append(icon(glyph),element('span','',name));
    flow.append(title,element('span','u2-body',detail));
    reading.append(flow);
  }

  const stateName = options.state && options.state !== 'default' ? options.state : treatment;
  const showState = options.showState ?? ['warning','destructive','disabled'].includes(stateName);
  if (showState && (spec.layout !== 'toggle' || stateName !== 'selected')) {
    const state = element('span','u2-state-token');
    if (stateGlyphs[stateName]) state.append(icon(stateGlyphs[stateName]));
    state.append(element('span','',options.stateText || (stateName === 'disabled' ? 'Unavailable' : titleCase(stateName))));
    if (spec.layout === 'icon') state.classList.add('u2-offscreen');
    reading.append(state);
  }
  return reading;
}

function renderAsset(key, options = {}) {
  const spec = specs.get(key);
  const state = options.state || 'default';
  const treatment = stateTreatment[state] || options.treatment || spec.treatment;
  const part = options.layer || 'all';
  const control = spec.kind === 'control';
  const node = element(control ? 'button' : 'div','u2-object');
  Object.assign(node.dataset,{ key, layout:spec.layout, treatment, state, layer:part });
  if (options.preferred) node.dataset.preferred = 'true';
  node.dataset.label = options.label || spec.label;
  node.style.setProperty('--u2-width',(options.width || spec.width)+'px');
  node.style.setProperty('--u2-height',spec.height+'px');
  const [start,end,top,bottom] = spec.insets;
  for (const [edge,value] of Object.entries({start,end,top,bottom})) node.style.setProperty('--u2-'+edge,value+'px');
  node.style.setProperty('--u2-slice',spec.slices.map(value => value+'px').join(' '));
  node.style.setProperty('--u2-cut',spec.slices.map((value,i) => value/([spec.height,spec.width,spec.height,spec.width][i])*100+'%').join(' '));

  if (control) {
    node.type = 'button';
    if (treatment === 'disabled') node.disabled = true;
    if (spec.layout === 'icon') node.setAttribute('aria-label',node.dataset.label);
    if (spec.layout === 'toggle') node.setAttribute('aria-pressed',String(options.on ?? treatment === 'selected'));
  }
  for (const art of ['shadow','housing','well','trim','emission']) {
    const layer = element('span','u2-art' + (art === 'emission' ? ' u2-emission' : ''));
    layer.dataset.part = art;
    layer.setAttribute('aria-hidden','true');
    layer.hidden = part !== 'all' && part !== art;
    layer.style.setProperty('--u2-source',sourceImage(spec,art));
    node.append(layer);
  }
  const frame = element('span','u2-frame');
  frame.setAttribute('aria-hidden','true');
  const boundary = element('span','u2-boundary');
  boundary.setAttribute('aria-hidden','true');
  node.append(makeContent(spec,options,treatment),frame,boundary);
  return node;
}

function applyBudget(scope, mode) {
  const objects = [...scope.querySelectorAll('.u2-object')];
  const eligible = objects.filter(node => treatments.get(node.dataset.treatment).rank > 0);
  const owner = mode === 'focal' && (eligible.find(node => node.dataset.preferred === 'true')
    || eligible.slice().sort((a,b) => treatments.get(b.dataset.treatment).rank - treatments.get(a.dataset.treatment).rank)[0]);
  for (const node of objects) {
    const { id,opacity } = treatments.get(node.dataset.treatment);
    let value = 0;
    if (node.dataset.layer === 'emission') value = 1;
    else if (id !== 'disabled' && mode === 'all') value = Math.max(.48,opacity);
    else if (mode === 'focal') value = node === owner ? opacity : Math.min(.14,opacity);
    node.dataset.lightOwner = String(node === owner);
    node.style.setProperty('--u2-emission',value);
  }
  return owner || null;
}

const hero = get('hero-command');
hero.append(renderAsset('primary',{label:'Inspect relay',preferred:true,width:212}));
applyBudget(hero,'focal');

const assetPicker = get('asset-picker');
const treatmentPicker = get('treatment-picker');
const statePicker = get('state-picker');
const budgetPicker = get('budget-picker');
function option(select,value,label) {
  const entry = element('option','',label);
  entry.value = value;
  select.append(entry);
}
for (const spec of data.components) option(assetPicker,spec.key,spec.name);
for (const treatment of treatments.values()) option(treatmentPicker,treatment.id,treatment.name);
for (const [id,label] of data.illumination.modes) option(budgetPicker,id,label);
treatmentPicker.value = specs.get(assetPicker.value).treatment;
function populateStates() {
  const spec = specs.get(assetPicker.value);
  const entries = spec.kind === 'control' ? controlStates : overlayStates;
  statePicker.replaceChildren();
  for (const id of entries) option(statePicker,id,titleCase(id));
  if (spec.key === 'confirmation') option(statePicker,'destructive','Destructive');
}
populateStates();

for (const [batch,name] of Object.entries(batchNames)) {
  const section = element('section','u2-batch');
  section.dataset.batch = batch;
  const grid = element('div','u2-family-grid');
  section.append(element('h3','u2-batch-heading','Batch ' + batch + ' · ' + name),grid);
  for (const spec of data.components.filter(item => item.batch === batch)) {
    const card = element('article','u2-candidate');
    card.dataset.batch = batch;
    const figure = element('div','u2-candidate-figure');
    figure.append(renderAsset(spec.key));
    applyBudget(figure,'focal');
    const controls = element('div','u2-card-links');
    const inspect = link('#inspector','Inspect layers ↗');
    inspect.addEventListener('click',() => {
      assetPicker.value = spec.key;
      treatmentPicker.value = spec.treatment;
      populateStates();
      updateInspector();
    });
    controls.append(inspect,link('manifests/'+spec.key+'.json','Manifest ↗'));
    card.append(figure,element('strong','',spec.name),element('p','muted',spec.description),controls);
    grid.append(card);
  }
  get('batches').append(section);
}

for (const treatment of treatments.values()) {
  const article = element('article','u2-treatment');
  const figure = element('div','u2-candidate-figure');
  const labels = { destructive:'Discard draft', disabled:'Open relay' };
  figure.append(renderAsset('primary', { treatment:treatment.id, showState:true,
    label:labels[treatment.id] || 'Inspect', icon:treatment.id === 'destructive' ? 'discard' : 'inspect' }));
  applyBudget(figure,'focal');
  article.append(figure,element('strong','',treatment.name),element('p','muted',treatment.rule));
  get('treatments').append(article);
}

function updateInspector() {
  const spec = specs.get(assetPicker.value);
  const opts = { treatment:treatmentPicker.value, state:statePicker.value, layer:get('layer-picker').value, showState:true };
  const viewport = get('layer-view');
  viewport.replaceChildren(renderAsset(spec.key,opts));
  applyBudget(viewport,'focal');
  const exploded = get('exploded-view');
  exploded.hidden = !get('explode').checked;
  exploded.replaceChildren();
  if (!exploded.hidden) {
    for (const [layer,label] of Object.entries(parts)) {
      const pane = element('figure');
      pane.append(renderAsset(spec.key,{...opts,layer}),element('figcaption','',label));
      exploded.append(pane);
      applyBudget(pane,'focal');
    }
  }
  get('object-spec').textContent = spec.width+' × '+spec.height+' pt · Finish '+spec.finish+' · '+spec.shape;
  get('object-manifest').href = 'manifests/'+spec.key+'.json';
}
assetPicker.addEventListener('change',() => {
  treatmentPicker.value = specs.get(assetPicker.value).treatment;
  populateStates();
  updateInspector();
});
for (const control of [treatmentPicker,statePicker,get('layer-picker'),get('explode')]) control.addEventListener('change',updateInspector);
updateInspector();

function sceneImage(key) {
  const art = images[key];
  const frame = element('div','u2-scene-image');
  frame.dataset.image = key;
  const photo = element('img');
  photo.src = art.path;
  photo.width = art.width;
  photo.height = art.height;
  photo.alt = art.alt;
  frame.append(photo);
  return frame;
}

function actions(entries, divider = false) {
  const row = element('div','u2-actions');
  row.dataset.divider = String(divider);
  row.append(...entries.map(([key,options]) => renderAsset(key,options)));
  return row;
}

function composeScene(key) {
  const scene = scenes[key];
  const nodes = [];
  const header = element('div','u2-device-header');
  header.append(element('span','','Datapad · Watch post'),element('span','u2-channel',scene.channel));
  nodes.push(header);
  if (scene.image) nodes.push(sceneImage(scene.image));
  const body = element('div','u2-composition');

  if (key === 'approach') {
    const prose = element('div','u2-narrative');
    prose.append(element('p','eyebrow','Approach'),element('h3','','Light at the door'),
      element('p','','The relay hums behind the open door. A warm band of light crosses the threshold.'));
    body.append(prose,renderAsset('status'),
      actions([['primary',{ label:'Inspect relay',preferred:true,width:212 }]]),
      actions([['secondary',{ label:'Talk' }],['tertiary',{ label:'Journal' }]]));
  } else if (key === 'inspection') {
    body.append(renderAsset('inspection',{dismiss:true}),
      actions([['primary',{ label:'Equip coupler',icon:'equip',preferred:true,width:216 }],['expand',{}]]),
      actions([['toggle',{treatment:'selected'}],['icon',{label:'Roll preview'}]],true),
      renderAsset('tooltip',{label:'Locator marker',body:'Shows the spot you are inspecting.'}));
  } else if (key === 'journal') {
    body.append(renderAsset('modal',{dismiss:true,treatment:'focal',preferred:true}),
      renderAsset('notification',{label:'Field note saved',body:'The doorway is marked in the journal.'}),
      actions([['secondary',{label:'Read note',icon:'plan'}],['tertiary',{label:'Back to scene',icon:'back',width:156}]]));
  } else {
    body.append(renderAsset('confirmation',{dismiss:true,showState:true,preferred:true}),
      actions([['secondary',{label:'Keep draft',icon:'plan'}]]),
      actions([['primary',{label:'Discard draft',icon:'discard',width:212,treatment:'destructive',showState:false}]],true));
  }
  nodes.push(body);
  return nodes;
}

const device = get('device');
function reportSize() {
  const target = Number(get('width-picker').value);
  const visible = Math.round(device.getBoundingClientRect().width);
  const label = visible === target ? target+' logical pt at browser zoom 100%.' :
    visible+' pt visible in this host. The selected plate is '+target+' pt.';
  if (get('scene-width').textContent !== label) get('scene-width').textContent = label;
}
function updatePortrait() {
  const scene = get('scene-picker').value;
  const budget = budgetPicker.value;
  device.replaceChildren(...composeScene(scene));
  device.style.setProperty('--device-width',get('width-picker').value+'px');
  device.dataset.large = String(get('big-type').checked);
  device.dataset.gray = String(get('grayscale').checked);
  device.dataset.fallback = String(get('fallback').checked);
  device.setAttribute('aria-label',scenes[scene].title+' portrait specimen');
  const owner = applyBudget(device,budget);
  get('cue-owner').textContent = device.dataset.fallback === 'true' ? 'Native fallback · artwork hidden.' :
    budget === 'off' ? 'All emitter masks off.' :
    budget === 'all' ? 'Diagnostic view · all eligible accents.' :
    owner ? 'Focal owner · '+owner.dataset.label : 'Ambient only.';
  reportSize();
}
for (const id of ['scene-picker','width-picker','budget-picker','big-type','grayscale','fallback']) get(id).addEventListener('change',updatePortrait);
new ResizeObserver(reportSize).observe(device);
updatePortrait();
