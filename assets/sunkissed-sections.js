/* Sunkissed extra sections: set builder, coverage finder, packing list, wet & dry.
   Uses window.SunkissedCart (theme.js) to add to the bag and open the drawer. */
(() => {
  const define = (n, c) => { if (!customElements.get(n)) customElements.define(n, c); };
  const money = (c) => (window.SunkissedFormatMoney ? window.SunkissedFormatMoney(c) : (c / 100).toFixed(2));
  const addToBag = async (items, btn, errEl) => {
    if (!items.length || !window.SunkissedCart) return;
    if (errEl) errEl.hidden = true;
    btn.classList.add('is-loading');
    try { await window.SunkissedCart.addItems(items); window.SunkissedCart.afterAdd(); btn.classList.add('is-added'); setTimeout(() => btn.classList.remove('is-added'), 1800); }
    catch (e) { if (errEl) { errEl.textContent = e.message; errEl.hidden = false; } }
    finally { btn.classList.remove('is-loading'); }
  };

  /* ---------- Set builder: one top + one bottom, sized separately ---------- */
  class SetBuilder extends HTMLElement {
    connectedCallback() {
      this.btn = this.querySelector('[data-setb-add]');
      this.err = this.querySelector('[data-setb-error]');
      this.addEventListener('change', (e) => {
        if (e.target.matches('.setb__radio')) this.pick(e.target);
        if (e.target.matches('[data-setb-variant]')) this.update();
      });
      this.btn?.addEventListener('click', () => addToBag(this.items(), this.btn, this.err));
      this.update();
    }
    pick(radio) {
      const row = radio.closest('[data-setb-row]');
      row.querySelectorAll('[data-setb-variant]').forEach((s) => { s.hidden = s.dataset.setbVariant !== radio.value; });
      this.update();
    }
    chosen(key) {
      const row = this.querySelector(`[data-setb-row="${key}"]`);
      const radio = row?.querySelector('.setb__radio:checked');
      if (!radio) return null;
      const sel = row.querySelector(`[data-setb-variant="${radio.value}"]`);
      const opt = sel?.selectedOptions[0];
      if (!opt || opt.disabled) return { title: radio.dataset.title, id: null, price: 0, size: '' };
      return { title: radio.dataset.title, id: Number(opt.value), price: Number(opt.dataset.price || 0), size: sel.options.length > 1 ? opt.textContent.trim() : '' };
    }
    items() { return ['top', 'bottom'].map((k) => this.chosen(k)).filter((c) => c && c.id).map((c) => ({ id: c.id, quantity: 1 })); }
    update() {
      let total = 0;
      let ready = 0;
      ['top', 'bottom'].forEach((k) => {
        const c = this.chosen(k);
        const li = this.querySelector(`[data-setb-pick="${k}"]`);
        if (!li) return;
        li.querySelector('[data-setb-name]').textContent = c ? c.title : this.dataset.empty;
        li.querySelector('[data-setb-size]').textContent = c && c.size ? c.size : '';
        li.classList.toggle('is-set', !!(c && c.id));
        if (c && c.id) { total += c.price; ready += 1; }
      });
      this.querySelector('[data-setb-total]').textContent = money(total);
      if (this.btn) this.btn.disabled = ready === 0;
    }
  }
  define('set-builder', SetBuilder);

  /* ---------- Coverage finder: first result matching both answers ---------- */
  class CoverageFinder extends HTMLElement {
    connectedCallback() {
      this.classList.add('is-ready');
      this.addEventListener('change', () => this.show());
      this.show();
      document.addEventListener('shopify:block:select', (e) => {
        if (!this.contains(e.target) || !e.target.matches('[data-covf-result]')) return;
        this.results().forEach((r) => r.classList.toggle('is-active', r === e.target));
      });
    }
    results() { return [...this.querySelectorAll('[data-covf-result]')]; }
    show() {
      const val = (q) => this.querySelector(`[data-covf-q="${q}"]:checked`)?.value;
      const cov = val('coverage');
      const sup = val('support');
      const fits = (r, k, v) => r.dataset[k] === 'any' || r.dataset[k] === v;
      const all = this.results();
      const hit = all.find((r) => fits(r, 'coverage', cov) && fits(r, 'support', sup))
        || all.find((r) => fits(r, 'coverage', cov)) || all[0];
      all.forEach((r) => r.classList.toggle('is-active', r === hit));
    }
  }
  define('coverage-finder', CoverageFinder);

  /* ---------- Packing list: tick, total, add checked ---------- */
  class PackingList extends HTMLElement {
    connectedCallback() {
      this.btn = this.querySelector('[data-packl-add]');
      this.err = this.querySelector('[data-packl-error]');
      this.addEventListener('change', () => this.update());
      this.btn?.addEventListener('click', () => addToBag(this.rows().map((r) => ({ id: Number(r.v.value), quantity: 1 })), this.btn, this.err));
      this.update();
    }
    rows() {
      return [...this.querySelectorAll('.packl__row')].map((row) => {
        const box = row.querySelector('[data-packl-check]');
        const v = row.querySelector('[data-packl-variant]');
        const opt = v?.tagName === 'SELECT' ? v.selectedOptions[0] : v;
        return { row, box, v, price: Number(opt?.dataset.price || 0), ok: box?.checked && !box.disabled && !(opt && opt.disabled) };
      }).filter((r) => r.ok);
    }
    update() {
      this.querySelectorAll('.packl__row').forEach((row) => {
        const v = row.querySelector('[data-packl-variant]');
        const opt = v?.tagName === 'SELECT' ? v.selectedOptions[0] : v;
        const p = row.querySelector('[data-packl-price]');
        if (p && opt) p.textContent = money(Number(opt.dataset.price || 0));
        row.classList.toggle('is-off', !row.querySelector('[data-packl-check]')?.checked);
      });
      const picked = this.rows();
      const c = this.querySelector('[data-packl-count]');
      if (c) c.textContent = (picked.length === 1 ? c.dataset.one : c.dataset.other).replace('[count]', picked.length);
      this.querySelector('[data-packl-total]').textContent = money(picked.reduce((n, r) => n + r.price, 0));
      if (this.btn) this.btn.disabled = picked.length === 0;
    }
  }
  define('packing-list', PackingList);

  /* ---------- Wet & dry comparison slider ---------- */
  class WetDry extends HTMLElement {
    connectedCallback() {
      const range = this.querySelector('.wetdry__range');
      const set = () => this.style.setProperty('--pos', `${range.value}%`);
      range?.addEventListener('input', set);
      set();
    }
  }
  define('wet-dry', WetDry);
})();
