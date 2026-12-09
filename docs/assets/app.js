'use strict';
const experiences = {
  play: {word: 'PLAY', tagline: 'THE NEXT SESSION IS YOURS.', kicker: 'GAMING, WITH ROOM TO EXPLORE', title: 'Your library has a home.', text: 'Open Steam or settle into Big Picture. Add Heroic for more game libraries and ProtonUp-Qt for compatibility tools, right from the Hub.', note: 'Steam comes from the Bazzite base. Heroic and ProtonUp-Qt are optional downloads. Game compatibility varies.'},
  create: {word: 'MAKE', tagline: 'FROM A SMALL IDEA TO SOMETHING REAL.', kicker: 'A TOOLKIT FOR YOUR NEXT IDEA', title: 'Follow that creative tangent.', text: 'Record with OBS Studio, edit in Kdenlive, paint with Krita, or build in Blender. Select the apps you want instead of installing the entire collection.', note: 'Creator applications are optional Flatpak downloads. The Hub leaves the final installation confirmation to you.'},
  protect: {word: 'KEEP', tagline: 'GOOD WORK DESERVES A SECOND COPY.', kicker: 'YOUR FILES, WITH A WAY BACK', title: 'Make the backup part of the plan.', text: 'Install Pika Backup, choose a destination, and configure a schedule. The included offline guide walks through your first backup and a test restore.', note: 'Backups do not start automatically. OS rollback and personal file backups serve different purposes.'}
};
const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function activateTab(tab) {
  tabs.forEach(item => { item.setAttribute('aria-selected', String(item === tab)); item.tabIndex = item === tab ? 0 : -1; });
  const data = experiences[tab.dataset.mode];
  document.querySelector('.graphic-large').textContent = data.word;
  document.querySelector('.graphic-small').textContent = data.tagline;
  ['kicker', 'title', 'text', 'note'].forEach(key => document.getElementById(`panel-${key}`).textContent = data[key]);
  document.getElementById('experience-panel').setAttribute('aria-labelledby', tab.id);
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => activateTab(tab));
  tab.addEventListener('keydown', event => {
    let target;
    if (event.key === 'ArrowRight') target = tabs[(index + 1) % tabs.length];
    if (event.key === 'ArrowLeft') target = tabs[(index + tabs.length - 1) % tabs.length];
    if (event.key === 'Home') target = tabs[0];
    if (event.key === 'End') target = tabs[tabs.length - 1];
    if (target) { event.preventDefault(); activateTab(target); target.focus(); }
  });
});
const hardware = document.getElementById('hardware');
hardware.addEventListener('change', () => {
  const messages = {
    desktop: 'This source recipe targets your hardware class: x86-64, KDE Plasma, Bazzite desktop. Device-specific testing is still required.',
    nvidia: 'This recipe is not configured for NVIDIA. A separate driver-specific base and hardware tests are required. Use the Bazzite hardware picker before choosing an image.',
    handheld: 'This edition is a desktop recipe, not a handheld image. Dedicated Gaming Mode needs a separate Bazzite Deck recipe and device-specific testing.'
  };
  document.getElementById('hardware-result').textContent = messages[hardware.value];
  document.getElementById('copy-command').disabled = hardware.value !== 'desktop';
});
document.getElementById('copy-command').addEventListener('click', async () => {
  const command = document.getElementById('build-command').textContent;
  const status = document.getElementById('copy-status');
  try {
    if (!navigator.clipboard) throw new Error('Clipboard unavailable');
    await navigator.clipboard.writeText(command);
    status.textContent = 'Copied. Follow the signing and build instructions first.';
  } catch (_) { status.textContent = 'Copy is unavailable here. Select and copy the command above.'; }
});
