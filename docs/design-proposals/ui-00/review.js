const layerNotes = {
  all: 'The illustration, lighting, content and touch region share registration and can change independently.',
  boundary: 'Native focus and touch geometry remain rectangular, even where the illustration has clipped corners.',
  illumination: 'A separate mask lights the inset strip while leaving the readable verb untouched.',
  content: 'The glyph, verb and accessibility label are supplied by the composition.',
  frame: 'The frame gives the verb plane a physical recess and can be shared across skins.',
  housing: 'The keyed silhouette and graphite tone define the object at the smallest size.',
  shadow: 'A soft contact shadow attaches the housing to its resting surface.'
};

const layerButtons = Array.from(document.querySelectorAll('[data-select]'));
const layers = Array.from(document.querySelectorAll('[data-layer]'));
for (const button of layerButtons) {
  button.addEventListener('click', () => {
    const selected = button.dataset.select;
    for (const other of layerButtons) {
      other.setAttribute('aria-pressed', String(other === button));
    }
    for (const layer of layers) {
      layer.classList.toggle('is-dimmed', selected !== 'all' && selected !== layer.dataset.layer);
    }
    document.querySelector('#layer-note').textContent = layerNotes[selected];
  });
}

const samples = {
  select: { title: 'Selected', frames: ['scale(1)', 'scale(1.04)', 'scale(1)'], duration: 180 },
  guard: { title: 'Guard', frames: ['scale(1)', 'scale(.96)', 'scale(1)'], duration: 320 },
  impact: { title: 'Impact', frames: ['translateX(0)', 'translateX(4px)', 'translateX(0)'], duration: 230 },
  reveal: { title: 'Reveal', frames: ['scale(.94)', 'scale(1.04)', 'scale(1)'], duration: 430 }
};

const stage = document.querySelector('.motion-stage');
const motionObject = stage.querySelector('.motion-object');
const reduceMotion = document.querySelector('#reduce-motion');
const systemMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
let currentAnimation;
function applyMotionPreference() {
  reduceMotion.checked = systemMotion.matches;
  reduceMotion.disabled = systemMotion.matches;
  currentAnimation?.cancel();
}
applyMotionPreference();
systemMotion.addEventListener('change', applyMotionPreference);
reduceMotion.addEventListener('change', () => currentAnimation?.cancel());

for (const button of document.querySelectorAll('[data-effect-choice]')) {
  button.addEventListener('click', () => {
    const effect = button.dataset.effectChoice;
    const sample = samples[effect];
    currentAnimation?.cancel();
    stage.dataset.effect = effect;
    document.querySelector('#motion-result').textContent = sample.title;
    if (!reduceMotion.checked) {
      currentAnimation = motionObject.animate(
        sample.frames.map(transform => ({ transform })),
        { duration: sample.duration, easing: 'cubic-bezier(.2,.76,.22,1)' }
      );
    }
  });
}

const portraitAction = document.querySelector('#portrait-action');
const portraitDetail = document.querySelector('#portrait-detail');
portraitAction.addEventListener('click', () => {
  portraitDetail.hidden = !portraitDetail.hidden;
  portraitAction.setAttribute('aria-expanded', String(!portraitDetail.hidden));
});
