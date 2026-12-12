// Original review glyphs use a single optical grid and remain separate from the housing.
const actionPaths = {
  move: 'M3 18h5l4-9 3 4h6m-5-3 5 3-5 3M10 6h5',
  talk: 'M4 5h16v11H11l-5 4v-4H4ZM8 10h.01m4 0h.01m4 0h.01',
  roll: 'm12 3 8 5v9l-8 4-8-4V8Zm0 0-5 9 5 9 5-9Zm-8 5 3 4h10l3-4',
  guard: 'M12 3 5 6v5c0 5 3 8 7 10 4-2 7-5 7-10V6Zm-3 9 2 2 4-4',
  inspect: 'M10.5 5a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11Zm4 10 5 5M8 10.5h5m-2.5-2.5v5',
  attack: 'm5 19 3-3m1 2-3-3m2 1 11-11 1 1-3 6-6 5m-6 2 1 1',
  equip: 'M4 7h16v12H4Zm4 0V4h8v3m-7 6h6m-3-3v6',
  end: 'M5 7h7v10H5m6-5h9m-3-3 3 3-3 3',
  plan: 'M6 3h9l3 3v15H6Zm3 6h6m-6 4h6m-6 4h4',
  force: 'M12 3v4m0 10v4M3 12h4m10 0h4M12 7l5 5-5 5-5-5Z',
  medpac: 'M4 8h16v12H4Zm4 0V5h8v3m-4 3v6m-3-3h6',
  discard: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13m-8 4v5m4-5v5',
  next: 'M5 12h13m-5-5 5 5-5 5',
  close: 'm6 6 12 12M18 6 6 18',
  pending: 'M7 4h10m-10 16h10M8 4v3l4 5-4 5v3m8-16v3l-4 5 4 5v3',
  confirmed: 'm5 12 4 4L19 6',
  warning: 'M12 4 3 20h18Zm0 6v4m0 3v.1',
  disabled: 'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16ZM6.5 6.5l11 11',
  selected: 'm8 5 8 7-8 7'
};

const buttonSizes = {
  compact: { width: 112, height: 48, start: 31, end: 17, top: 9, bottom: 15 },
  standard: { width: 176, height: 56, start: 34, end: 24, top: 10, bottom: 16 },
  extended: { width: 256, height: 62, start: 36, end: 26, top: 11, bottom: 17 }
};

const buttonFixtures = [
  { label: 'Move', size: 'compact', placement: 'text', hierarchy: 'secondary', icon: 'move' },
  { label: 'Talk', size: 'compact', placement: 'leading', hierarchy: 'secondary', icon: 'talk' },
  { label: 'Roll', size: 'compact', placement: 'icon', hierarchy: 'tertiary', icon: 'roll' },
  { label: 'Guard', size: 'standard', placement: 'leading', hierarchy: 'primary', icon: 'guard' },
  { label: 'Inspect', size: 'standard', placement: 'leading', hierarchy: 'primary', icon: 'inspect' },
  { label: 'Attack', size: 'standard', placement: 'text', hierarchy: 'primary', icon: 'attack' },
  { label: 'Equip Item', size: 'standard', placement: 'leading', hierarchy: 'secondary', icon: 'equip' },
  { label: 'End Turn', size: 'standard', placement: 'trailing', hierarchy: 'secondary', icon: 'end' },
  { label: 'Submit Plan', size: 'extended', placement: 'dual', hierarchy: 'primary', icon: 'plan', trailing: 'next' },
  { label: 'Force Technique', size: 'extended', placement: 'leading', hierarchy: 'primary', icon: 'force' },
  { label: 'Review Turn Plan', size: 'extended', placement: 'dual', hierarchy: 'primary', icon: 'plan', trailing: 'next' },
  { label: 'Use Medpac', size: 'standard', placement: 'leading', hierarchy: 'secondary', icon: 'medpac' },
  { label: 'Discard', size: 'standard', placement: 'leading', hierarchy: 'destructive', icon: 'discard' },
  { label: 'Continue', size: 'standard', placement: 'trailing', hierarchy: 'tertiary', icon: 'next' }
];

const statusLabels = {
  selected: 'Selected', disabled: 'Unavailable', pending: 'Pending', confirmed: 'Confirmed', warning: 'Warning', destructive: 'Destructive action'
};

function actionIcon(name, type = 'action-icon') {
  const namespace = 'http://www.w3.org/2000/svg';
  const icon = document.createElementNS(namespace, 'svg');
  icon.setAttribute('viewBox', '0 0 24 24');
  icon.setAttribute('class', type);
  icon.setAttribute('aria-hidden', 'true');
  icon.setAttribute('focusable', 'false');
  const path = document.createElementNS(namespace, 'path');
  path.setAttribute('d', actionPaths[name]);
  icon.append(path);
  return icon;
}

function registerButton(object, content, fixture, state) {
  const { label, size, placement, hierarchy, icon, trailing } = fixture;
  const art = hierarchy === 'primary' || hierarchy === 'destructive';
  const centered = placement === 'icon';
  const fittedSize = placement === 'dual' && size === 'compact' ? 'standard' : size;
  const box = buttonSizes[fittedSize];
  const insets = art ? box : { start: 14, end: 14, top: 9, bottom: 10 };
  object.dataset.size = fittedSize;
  object.dataset.placement = placement;
  object.dataset.hierarchy = hierarchy;
  object.dataset.housing = art ? 'registered' : 'quiet';
  object.style.setProperty('--object-width', (centered ? 64 : box.width) + 'px');
  object.style.setProperty('--object-height', box.height + 'px');
  for (const edge of ['start', 'end', 'top', 'bottom']) {
    object.style.setProperty('--plane-' + edge, (centered && art && (edge === 'start' || edge === 'end') ? 14 : insets[edge]) + 'px');
  }

  const group = element('span', 'action-group');
  if (placement === 'leading' || placement === 'dual' || centered) group.append(actionIcon(icon));
  if (placement !== 'icon') group.append(element('span', 'action-label', label));
  if (placement === 'trailing' || placement === 'dual') group.append(actionIcon(trailing || icon));
  content.append(group);

  const status = statusLabels[state];
  if (status) {
    const note = element('span', 'button-status');
    const glyph = state === 'destructive' ? 'warning' : state;
    note.append(actionIcon(glyph, 'status-icon'), element('span', '', status));
    content.append(note);
  }
  if (centered || object.tagName === 'BUTTON') object.setAttribute('aria-label', label);
  if (centered && object.tagName !== 'BUTTON') {
    object.setAttribute('role', 'img');
    object.setAttribute('aria-label', status ? label + ', ' + status : label);
  }
}
