const system = window.GenesisDesignSystem;
for (const [name, tone] of Object.entries(system.palette)) {
  document.documentElement.style.setProperty('--' + name, tone);
}
const stateCues = {
  default: '', pressed: '↧', focused: '□', selected: '▸', disabled: '⊘',
  pending: '⌛', confirmed: '✓', warning: '⚠', destructive: '!'
};
const labels = {
  shadow: 'Contact shadow', housing: 'Housing', well: 'Recessed well',
  rim: 'Rim and trim', emission: 'Illumination mask', content: 'Live content',
  state: 'State overlay', boundary: 'Touch or visual bounds'
};
const layerOrder = ['shadow', 'housing', 'well', 'rim', 'emission'];
const byId = id => document.getElementById(id);

function element(tag, classes, content) {
  const node = document.createElement(tag);
  if (classes) node.className = classes;
  if (content) node.textContent = content;
  return node;
}

function previewArt(kind, part, finish) {
  const name = part === 'housing' ? 'housing-' + finish : part;
  const path = 'proof/' + kind + '/' + name;
  return 'image-set(url("' + path + '@2x.png") 2x, url("' + path + '@3x.png") 3x)';
}

function renderObject(kind, finish, state, layer = 'all', action, fixture) {
  const spec = system.proof[kind];
  const interactive = kind === 'cartridge' && action;
  const object = element(interactive ? 'button' : 'div', 'object' + (layer === 'all' ? '' : ' layer-only'));
  object.dataset.object = kind;
  object.dataset.state = state;
  object.dataset.layer = layer;
  object.dataset.finish = finish;
  object.style.setProperty('--object-width', spec.width + 'px');
  object.style.setProperty('--object-height', spec.height + 'px');
  object.style.setProperty('--slice', spec.margin + 'px');
  object.style.setProperty('--slice-x', (spec.margin / spec.width * 100) + '%');
  object.style.setProperty('--slice-y', (spec.margin / spec.height * 100) + '%');
  for (const part of layerOrder) {
    const image = element('span', 'art-layer');
    image.dataset.part = part;
    image.dataset.inactive = String(layer !== 'all' && layer !== part);
    image.setAttribute('aria-hidden', 'true');
    image.style.setProperty('--layer-image', previewArt(kind, part, finish));
    object.append(image);
  }

  const stateName = system.states.find(item => item.id === state).name;
  const content = element(kind === 'cartridge' ? 'span' : 'div', 'object-content');
  if (kind === 'cartridge') {
    const example = fixture || buttonFixtures.find(item => item.label === (state === 'destructive' ? 'Discard' : 'Inspect'));
    registerButton(object, content, example, state);
    if (interactive) {
      object.type = 'button';
      object.classList.add('demo-hit');
      object.setAttribute('aria-expanded', 'true');
      object.setAttribute('aria-controls', 'mobile-inspection');
      object.addEventListener('click', action);
    }
  } else {
    const example = fixture || { context: 'Field instrument', title: 'Signal coupler', description: 'Carbon contact bed with a recessed ceramic shell.' };
    const header = element('div', 'overlay-topline');
    const title = element('div');
    title.append(element('p', 'object-type', example.context), element('strong', 'type-heading', example.title));
    const close = element(action ? 'button' : 'span', 'overlay-dismiss');
    close.append(actionIcon('close'));
    if (action) {
      close.type = 'button';
      close.setAttribute('aria-label', 'Close inspection preview');
      close.addEventListener('click', action);
    } else {
      close.setAttribute('aria-hidden', 'true');
    }
    header.append(title, close);
    content.append(header, element('p', 'type-narrative', example.description));
    if (statusLabels[state]) {
      const note = element('p', 'button-status');
      note.append(actionIcon(state === 'destructive' ? 'warning' : state, 'status-icon'), element('span', '', statusLabels[state]));
      content.append(note);
    }
  }
  object.append(content);

  const frame = element('span', 'object-state-frame');
  frame.setAttribute('aria-hidden', 'true');
  const boundary = element('span', 'object-boundary');
  boundary.dataset.show = String(layer === 'boundary');
  boundary.setAttribute('aria-hidden', 'true');
  object.append(frame, boundary);
  if (layer === 'all' && state !== 'default' && !action && !fixture) {
    const figure = element('figure', 'objects-for-review');
    figure.append(object, element('figcaption', 'object-caption', stateName));
    return figure;
  }
  return object;
}

function combinedPreview(finish) {
  return [renderObject('overlay', finish, 'default'), renderObject('cartridge', finish, 'default')];
}

byId('hero-proof').append(...combinedPreview('b'));

for (const [name, tone] of Object.entries(system.palette)) {
  const row = element('li');
  const sample = element('i');
  sample.style.setProperty('--swatch', tone);
  const text = element('span', '', name[0].toUpperCase() + name.slice(1));
  text.append(element('code', '', tone));
  row.append(sample, text);
  byId('palette').append(row);
}
const metrics = Object.entries({
  'Body text': system.typography.bodyPt + ' pt',
  'Secondary text': system.typography.secondaryPt + ' pt',
  'Touch target': system.accessibility.targetMinPt + ' × ' + system.accessibility.targetMinPt + ' pt',
  'Preferred target gap': system.accessibility.targetGapPt + ' pt',
  'Normal text contrast': system.accessibility.textContrast + ':1',
  'Raster density': system.accessibility.density.join('×, ') + '×',
  'Key light': system.geometry.keyLight.direction
});
for (const [label, value] of metrics) {
  const row = element('div');
  row.append(element('dt', '', label), element('dd', '', value));
  byId('metrics').append(row);
}

for (const material of system.materials) {
  const card = element('article', 'material');
  card.dataset.material = material.id.split('.').at(-1);
  const samples = element('div', 'swatch-row');
  samples.setAttribute('aria-hidden', 'true');
  samples.style.setProperty('--low', material.tones[0]);
  samples.style.setProperty('--mid', material.tones[1]);
  samples.style.setProperty('--high', material.tones[2]);
  samples.append(element('span', 'swatch-large'), element('span', 'swatch-small'));
  card.append(samples, element('h3', '', material.name), element('code', 'token-id', material.id),
    element('p', '', material.finish), element('p', '', material.uses));
  byId('material-grid').append(card);
}

const primitivePaths = [
  'M5 16 16 5h20v20H5Z', 'M6 24V6h30v18M9 25V9h24v16', 'M7 16h28m-24 4h20m-15 4h10',
  'M5 5h32v20H5Zm5 4h22v12H10Z', 'M10 18h18l6-6m-24 9h18l6-6',
  'M6 14h30', 'M20 6a9 9 0 1 0 .01 0M20 11l4 3-4 4-4-4Z',
  'M13 8v14m7-14v14m7-14v14', 'M5 11V5h8m16 0h8v6m0 6v8h-8m-16 0H5v-8', 'M21 4l10 6v11l-10 5-10-5V10ZM21 11v8'
];
for (const [index, primitive] of system.primitives.entries()) {
  const item = element('article', 'primitive');
  const box = element('span');
  const drawing = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  drawing.setAttribute('viewBox', '0 0 42 30');
  drawing.setAttribute('aria-hidden', 'true');
  const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  path.setAttribute('d', primitivePaths[index]);
  drawing.append(path);
  box.append(drawing);
  item.append(box, element('h3', '', primitive.name), element('p', '', primitive.detail));
  byId('primitive-grid').append(item);
}

function buildFamily(entries, target) {
  for (const family of entries) {
    const detail = element('details');
    detail.append(element('summary', '', family.name), element('p', 'token-id', family.id),
      element('p', '', family.silhouette + '. ' + family.role),
      element('p', '', family.parts),
      element('p', '', family.states.map(id => system.states.find(state => state.id === id).name).join(' · ')));
    target.append(detail);
  }
}

buildFamily(system.families.controls, byId('control-list'));
buildFamily(system.families.overlays, byId('overlay-list'));
for (const state of system.states) {
  const card = element('article', 'state-card');
  const sample = element('h3', 'state-sample', (stateCues[state.id] ? stateCues[state.id] + '  ' : '') + state.name);
  sample.dataset.state = state.id;
  card.append(sample, element('p', '', state.appearance));
  byId('state-grid').append(card);

}

function updateInspector() {
  const kind = byId('choose-object').value;
  const finish = byId('choose-finish').value;
  const stateControl = byId('choose-state');
  const previous = stateControl.value;
  const family = [...system.families.controls, ...system.families.overlays].find(item => item.id === system.proof[kind].id);
  const options = system.states.filter(item => family.states.includes(item.id)).map(item => {
    const option = element('option', '', item.name);
    option.value = item.id;
    return option;
  });
  if (stateControl.options.length !== options.length) stateControl.replaceChildren(...options);
  const state = family.states.includes(previous) ? previous : 'default';
  stateControl.value = state;
  const layer = byId('choose-layer').value;
  const gallery = byId('exploded-grid');
  const spec = system.proof[kind];
  const showExploded = byId('explode').checked;
  const preview = renderObject(kind, finish, state, layer);
  byId('layer-preview').replaceChildren(preview);
  byId('art-stage').classList.toggle('grayscale', byId('grayscale').checked);
  gallery.hidden = !showExploded;
  gallery.replaceChildren();
  if (showExploded) {
    for (const [part, name] of Object.entries(labels)) {
      const figure = element('figure');
      figure.append(renderObject(kind, finish, state, part), element('figcaption', '', name));
      gallery.append(figure);
    }
  }
  const stateName = system.states.find(item => item.id === state).name;
  const label = layer === 'all' ? 'All layers' : labels[layer];
  byId('inspector-info').textContent = spec.width + ' × ' + spec.height + ' pt · ' + stateName + ' · ' + label;
}
for (const control of ['choose-object', 'choose-finish', 'choose-state', 'choose-layer', 'explode', 'grayscale']) {
  byId(control).addEventListener('change', updateInspector);
}
updateInspector();

const mobile = byId('mobile-window');
const mobileProof = byId('mobile-proof');
function toggleInspection() {
  const viewed = byId('mobile-inspection');
  viewed.hidden = !viewed.hidden;
  const trigger = mobileProof.querySelector('.demo-hit');
  trigger.setAttribute('aria-expanded', String(!viewed.hidden));
  if (viewed.hidden) trigger.focus();
}
const inspection = renderObject('overlay', 'b', 'default', 'all', toggleInspection);
inspection.id = 'mobile-inspection';
mobileProof.append(inspection, renderObject('cartridge', 'b', 'default', 'all', toggleInspection));
function updateMobile() {
  const requested = byId('choose-width').value;
  mobile.style.setProperty('--mobile-width', requested + 'px');
  mobile.classList.toggle('large-type', byId('large-text').checked);
  mobile.classList.toggle('native-fallback', byId('fallback').checked);
  const displayed = Math.round(mobile.getBoundingClientRect().width);
  byId('preview-width').textContent = displayed === Number(requested)
    ? requested + ' logical pt at browser zoom 100%.'
    : displayed + ' pt visible. Use a wider window to inspect the selected ' + requested + ' pt width.';
}
for (const control of ['choose-width', 'large-text', 'fallback']) {
  byId(control).addEventListener('change', updateMobile);
}
new ResizeObserver(updateMobile).observe(mobile);
updateMobile();

for (const [finish, title, summary] of [
  ['a', 'A · Procedural graphite', 'The authored tonal ramp provides the baseline across sizes.'],
  ['b', 'B · Ceramic detail', 'Both housings share one qualified texture source beneath the authored rim.']
]) {
  const comparison = element('article', 'candidate');
  const stack = element('div', 'example-stack');
  stack.append(...combinedPreview(finish), renderObject('cartridge', finish, 'default', 'all', undefined,
    buttonFixtures.find(item => item.label === 'Review Turn Plan')));
  comparison.append(element('h3', '', title), stack, element('p', 'muted', summary));
  byId('candidate-grid').append(comparison);
}
