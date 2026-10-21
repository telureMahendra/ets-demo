/* Empire SoftTech - small, dependency-free site script.
   Pages work without it; it only adds the mobile menu, the contact form
   submission and the project detail view. */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // Contact form (same backend endpoint and payload as the previous site)
  var form = document.getElementById('enquiry-form');
  if (form) {
    var ENDPOINT = 'https://portfolio-server-pigb.onrender.com/contact/contactEmpire';
    var status = document.getElementById('form-status');
    var btn = form.querySelector('button[type="submit"]');

    var show = function (kind, text) {
      status.className = 'form-status show ' + kind;
      status.textContent = text;
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      if (f.website && f.website.value) { return; } // honeypot
      if (!form.checkValidity()) { form.reportValidity(); return; }

      var lines = [
        'Company: ' + (f.company.value || '-'),
        'Phone: ' + (f.phone.value || '-'),
        'Looking for: ' + f.need.value,
        'Budget: ' + (f.budget.value || '-'),
        'Timeline: ' + (f.timeline.value || '-'),
        '',
        f.message.value
      ];
      var payload = {
        name: f.name.value.trim(),
        email: f.email.value.trim(),
        subject: 'Website enquiry: ' + f.need.value,
        message: lines.join('\n')
      };

      btn.disabled = true;
      show('ok', 'Sending your enquiry… this can take a few seconds.');
      fetch(ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (r) {
        if (!r.ok) { throw new Error('HTTP ' + r.status); }
        form.reset();
        show('ok', 'Thank you. Your enquiry has been sent and we will get back to you by email.');
      }).catch(function () {
        show('err', 'Sorry, we could not send your enquiry. Please email contact@empiresofttech.in directly.');
      }).then(function () { btn.disabled = false; });
    });
  }

  // Project detail view: project.html?id=<slug>
  var detail = document.getElementById('project-detail');
  if (detail) {
    var id = new URLSearchParams(location.search).get('id');
    var list = document.getElementById('project-list');
    if (id) {
      fetch('data/projects.json').then(function (r) { return r.json(); }).then(function (all) {
        var p = all.filter(function (x) { return x.slug === id && x.visibility !== 'confidential'; })[0];
        if (!p) { return; }
        var el = function (tag, text, cls) {
          var n = document.createElement(tag);
          if (cls) { n.className = cls; }
          if (text) { n.textContent = text; }
          return n;
        };
        var li = function (items) {
          var ul = el('ul', '', 'check-list');
          items.forEach(function (t) { ul.appendChild(el('li', t)); });
          return ul;
        };
        document.title = p.title + ' – Selected Work | Empire SoftTech';
        var canonical = document.querySelector('link[rel="canonical"]');
        if (canonical) { canonical.href = 'https://empiresofttech.in/project.html?id=' + encodeURIComponent(p.slug); }
        var h1 = document.querySelector('.page-hero h1');
        if (h1) { h1.textContent = p.title; }
        var lead = document.querySelector('.page-hero p');
        if (lead) { lead.textContent = p.shortDescription; }

        var meta = el('dl', '', 'detail-meta');
        [['Industry', p.industry], ['Solution type', p.category], ['Platforms', p.platforms.join(', ')]].forEach(function (m) {
          var d = el('div'); d.appendChild(el('dt', m[0])); d.appendChild(el('dd', m[1])); meta.appendChild(d);
        });
        detail.appendChild(meta);
        detail.appendChild(el('h2', 'Overview'));
        detail.appendChild(el('p', p.fullDescription));
        if (p.features && p.features.length) { detail.appendChild(el('h2', 'Key capabilities')); detail.appendChild(li(p.features)); }
        if (p.technologies && p.technologies.length) {
          detail.appendChild(el('h2', 'Technology stack'));
          var tr = el('div', '', 'tag-row');
          p.technologies.forEach(function (t) { tr.appendChild(el('span', t, 'tag')); });
          detail.appendChild(tr);
        }
        var actions = el('div', '', 'cta-row');
        if (p.externalLink) {
          var a = el('a', p.externalLabel || 'Visit project', 'btn btn-primary');
          a.href = p.externalLink; a.target = '_blank'; a.rel = 'noopener noreferrer';
          actions.appendChild(a);
        }
        var back = el('a', 'All projects', 'btn btn-secondary'); back.href = 'project.html';
        actions.appendChild(back);
        detail.appendChild(actions);
        detail.hidden = false;
        if (list) { list.hidden = true; }
      }).catch(function () { /* fall back to the static list */ });
    }
  }
})();
