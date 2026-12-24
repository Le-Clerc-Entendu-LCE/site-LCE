import '../scss/main.scss';
import 'bootstrap/js/dist/collapse';
import 'bootstrap/js/dist/dropdown';
// Accordion is built on Collapse — no separate import needed.

import { mountLayout } from './layout.js';

// Filtre des actualités par thème (page Actualités uniquement).
// Les puces CCN et CRPCEN sont des liens externes, pas des filtres.
function initActualitesFiltres() {
  const barre = document.querySelector('[data-actualites-filtres]');
  if (!barre) return;

  const boutons = barre.querySelectorAll('button[data-filter]');
  const cartes = document.querySelectorAll('.news-card[data-cat]');
  const statut = document.getElementById('actualites-filtre-statut');

  boutons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const filtre = btn.dataset.filter;
      boutons.forEach((b) => {
        const actif = b === btn;
        b.classList.toggle('active', actif);
        b.setAttribute('aria-pressed', actif ? 'true' : 'false');
      });

      let visibles = 0;
      cartes.forEach((carte) => {
        const categories = (carte.dataset.cat || '').split(' ');
        const montre = filtre === 'all' || categories.includes(filtre);
        const colonne = carte.closest('.col-md-6, .col-lg-4') || carte;
        colonne.hidden = !montre;
        if (montre) visibles += 1;
      });

      if (statut) {
        statut.textContent =
          visibles +
          (visibles > 1 ? ' actualités affichées' : ' actualité affichée');
      }
    });
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const activeKey = document.body.dataset.page || '';
  mountLayout(activeKey);
  initActualitesFiltres();
});
