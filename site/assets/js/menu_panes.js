/* LAMBORGHINI MIAMI — the two-panel menu, 1:1 with the live site's aan-nav-panes.js (9 Dec 2026, Alex).
   ≥768: rail + stage side by side; hover (fine pointers, 90 ms) or click picks a section; the current page's
   section (data-home) opens first, otherwise the first. <768: tap a section → its links with Back.
   Open/close, Escape, focus trap stay in main_v4.js. Loaded after it. */
(() => {
    const wrap = document.querySelector('[data-panes]');
    if (!wrap) return;
    const menu = wrap.closest('[data-menu]');
    const panel = wrap.closest('.menu__panel');
    const wide = window.matchMedia('(min-width: 768px)');
    const hoverable = window.matchMedia('(hover: hover) and (pointer: fine)');
    const sections = [...wrap.querySelectorAll('.panes__sec')].map((btn) => ({
        btn,
        pane: document.getElementById(btn.getAttribute('aria-controls')),
    }));
    sections.forEach((s) => { s.back = s.pane.querySelector('.panes__back'); });
    const home = sections.find((s) => s.btn.hasAttribute('data-home')) || sections[0];
    let active = null, hoverT = 0;

    function show(s) {
        sections.forEach((x) => {
            const on = x === s;
            x.pane.hidden = !on;
            x.btn.setAttribute('aria-expanded', String(on));
            x.btn.classList.toggle('is-active', on);
        });
        active = s;
    }
    function pick(s, byKeyboard) {
        if (wide.matches) {
            if (active !== s) show(s);
            if (byKeyboard) s.pane.querySelector('.panes__lead a, .panes__list a')?.focus();
        } else {
            show(s);
            wrap.classList.add('is-drilled');
            if (panel) panel.scrollTop = 0;
            if (byKeyboard) s.back?.focus();
        }
    }
    function undrill(focusBtn) {
        const was = active;
        wrap.classList.remove('is-drilled');
        show(null);
        if (focusBtn && was) was.btn.focus();
    }
    function reset() {
        clearTimeout(hoverT);
        wrap.classList.remove('is-drilled');
        show(wide.matches ? home : null);
    }
    sections.forEach((s) => {
        s.btn.addEventListener('click', (e) => pick(s, e.detail === 0));
        s.btn.addEventListener('mouseenter', () => {
            if (!wide.matches || !hoverable.matches) return;
            clearTimeout(hoverT);
            hoverT = setTimeout(() => pick(s, false), 90);
        });
        s.btn.addEventListener('mouseleave', () => clearTimeout(hoverT));
        s.back?.addEventListener('click', () => undrill(true));
    });
    reset();
    wide.addEventListener('change', reset);
    // every opening starts from the home section (the live site resets on show)
    document.querySelector('[data-menu-open]')?.addEventListener('click', reset);
    // in-page links in the stage close the menu like the rest (main_v4.js binds [data-menu-link] at load)
    menu?.addEventListener('click', (e) => {
        const a = e.target.closest('.panes a[href^="#"]');
        if (a && !a.hasAttribute('data-menu-link')) menu.querySelector('[data-menu-close]')?.click();
    });
})();
