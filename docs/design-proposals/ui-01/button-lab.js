const stage = byId('lab-stage');
const preview = byId('lab-preview');
const labelPicker = byId('lab-label');
const statePicker = byId('lab-state');
const stageNames = { single: 'Single control', overlay: 'Datapad · Object inspection', review: 'Datapad · Plan review', adjacent: 'Datapad · Adjacent controls' };
const planReview = { context: 'Turn proposal', title: 'Review turn plan', description: 'Check your staged choices before sending the plan.' };

for (const [index, item] of buttonFixtures.entries()) {
  const option = element('option', '', item.label);
  option.value = index;
  labelPicker.append(option);
}
labelPicker.value = String(buttonFixtures.findIndex(item => item.label === 'Inspect'));
for (const state of system.states) {
  const option = element('option', '', state.name);
  option.value = state.id;
  statePicker.append(option);
}

function buttonFigure(fixture, finish, state) {
  const sample = element('figure', 'lab-example');
  const object = renderObject('cartridge', finish, state, 'all', undefined, fixture);
  const caption = fixture.placement === 'icon' ? fixture.label + ' · ' : '';
  const fitted = object.dataset.size;
  sample.append(object, element('figcaption', '', caption + fitted[0].toUpperCase() + fitted.slice(1) + ' · ' +
    fixture.placement + (state === 'default' ? '' : ' · ' + system.states.find(item => item.id === state).name)));
  return sample;
}

function selectedFixture() {
  return {
    ...buttonFixtures[Number(labelPicker.value)],
    placement: byId('lab-placement').value,
    size: byId('lab-size').value,
    hierarchy: byId('lab-hierarchy').value
  };
}

function applyFixture() {
  const fixture = buttonFixtures[Number(labelPicker.value)];
  byId('lab-placement').value = fixture.placement;
  byId('lab-size').value = fixture.size;
  byId('lab-hierarchy').value = fixture.hierarchy;
}

function specimen(label, finish, state = 'default') {
  const fixture = buttonFixtures.find(item => item.label === label);
  return renderObject('cartridge', finish, state, 'all', undefined, fixture);
}

function previewSize() {
  const requested = Number(byId('lab-width').value);
  const current = Math.round(stage.getBoundingClientRect().width);
  const note = current === requested
    ? requested + ' logical pt at browser zoom 100%.'
    : current + ' pt visible in this window. The selected frame is ' + requested + ' pt.';
  if (byId('lab-size-readout').textContent !== note) byId('lab-size-readout').textContent = note;
}

function updateLab() {
  const scene = byId('lab-scene').value;
  const finish = byId('lab-finish').value;
  const state = statePicker.value;
  stage.style.setProperty('--lab-width', byId('lab-width').value + 'px');
  stage.dataset.type = byId('lab-large').checked ? 'large' : 'standard';
  stage.dataset.gray = String(byId('lab-gray').checked);
  stage.dataset.light = byId('lab-light').value;
  stage.classList.toggle('native-fallback', byId('lab-fallback').checked);
  byId('lab-stage-label').textContent = stageNames[scene];
  byId('lab-single-choices').hidden = scene !== 'single';
  preview.replaceChildren();
  if (scene === 'single') {
    preview.append(buttonFigure(selectedFixture(), finish, state));
  } else {
    const row = element('div', 'adjacent-controls');
    if (scene === 'overlay' || scene === 'review') {
      const subject = scene === 'review' ? planReview : undefined;
      const focal = subject ? 'Submit Plan' : 'Review Turn Plan';
      preview.append(renderObject('overlay', finish, 'default', 'all', undefined, subject), specimen(focal, finish, state));
      if (!subject) row.append(specimen('Equip Item', finish));
      row.append(specimen('Continue', finish));
      preview.append(row);
    } else {
      const separated = element('div', 'destructive-zone');
      separated.append(specimen('Discard', finish));
      row.append(specimen('Move', finish), specimen('Talk', finish), specimen('Roll', finish));
      preview.append(specimen('Submit Plan', finish, state), row, separated);
    }
  }
  previewSize();
}

labelPicker.addEventListener('change', applyFixture);
for (const control of document.querySelectorAll('.lab-settings :is(select,input)')) {
  control.addEventListener('change', updateLab);
}
new ResizeObserver(previewSize).observe(stage);
applyFixture();
updateLab();

for (const fixture of buttonFixtures) {
  const row = element('div', 'lab-lookup');
  const finish = fixture.size === 'compact' ? 'a' : 'b';
  row.append(buttonFigure(fixture, finish, fixture.hierarchy === 'destructive' ? 'destructive' : 'default'));
  byId('lab-lookups').append(row);
}

const typeExamples = [
  ['Button label', 'type-label', 'Submit Plan', '16 pt · weight 650 · +0.01 em'],
  ['Narrative text', 'type-narrative', 'A small light warms the seam where the coupler meets its housing.', '17 pt · weight 400 · 1.48 line height'],
  ['Item and character title', 'type-item', 'Signal Coupler / Aero', '28 pt · serif 400 · 1.14 line height'],
  ['Overlay heading', 'type-heading', 'Object inspection', '24 pt · serif 400 · 1.16 line height'],
  ['Telemetry', 'type-telemetry', 'Charge 08 / 12', '16 pt · weight 630 · tabular figures'],
  ['Technical metadata', 'type-metadata', 'Coupler / rev 03', '13 pt · weight 550 · +0.07 em'],
  ['Navigation', 'type-navigation', 'Datapad   ·   Journal', '15 pt · weight 620 · 1.30 line height'],
  ['Status indicator', 'type-status', 'Confirmed', '14 pt · weight 630 · glyph and live text']
];
for (const [role, style, sample, detail] of typeExamples) {
  const card = element('article', 'type-card');
  const example = element('p', 'type-spec ' + style, sample);
  if (style === 'type-status') example.prepend(actionIcon('confirmed', 'status-icon'));
  card.append(element('h3', 'eyebrow', role), example, element('p', 'type-detail', detail));
  byId('type-grid').append(card);
}
