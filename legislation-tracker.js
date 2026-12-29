/* The renewables legislation tracker (legislation-tracker.html).
 *
 * Reads two published files:
 *   data/processed/state_bills.json      every bill, with the labels and
 *                                        definitions of its codes
 *                                        (scripts/legislation_tracker.py)
 *   data/processed/state_policies.json   state siting law in force
 *
 * Views, one per hash:
 *   #/                 overview
 *   #/states           every state
 *   #/state/KY         one state
 *   #/bills?state=KY   every bill, filtered and sorted by the query
 *   #/bill/2132878     one bill
 *   #/sessions         when each session ends and its bills die
 *   #/law              state siting law in force
 *   #/guide            what the words mean
 *
 * Topics, effects and stages come from the file, never from this code.
 */
(function () {
  'use strict';

  const PATHS = { bills: './data/processed/state_bills.json', law: './data/processed/state_policies.json' };
  const DOWNLOAD = './data/processed/state_bills.csv';
  const ROWS = 50;
  const STATES = {
    AL: 'Alabama', AK: 'Alaska', AZ: 'Arizona', AR: 'Arkansas', CA: 'California', CO: 'Colorado', CT: 'Connecticut',
    DE: 'Delaware', DC: 'District of Columbia', FL: 'Florida', GA: 'Georgia', HI: 'Hawaii', ID: 'Idaho', IL: 'Illinois',
    IN: 'Indiana', IA: 'Iowa', KS: 'Kansas', KY: 'Kentucky', LA: 'Louisiana', ME: 'Maine', MD: 'Maryland',
    MA: 'Massachusetts', MI: 'Michigan', MN: 'Minnesota', MS: 'Mississippi', MO: 'Missouri', MT: 'Montana',
    NE: 'Nebraska', NV: 'Nevada', NH: 'New Hampshire', NJ: 'New Jersey', NM: 'New Mexico', NY: 'New York',
    NC: 'North Carolina', ND: 'North Dakota', OH: 'Ohio', OK: 'Oklahoma', OR: 'Oregon', PA: 'Pennsylvania',
    RI: 'Rhode Island', SC: 'South Carolina', SD: 'South Dakota', TN: 'Tennessee', TX: 'Texas', UT: 'Utah',
    VT: 'Vermont', VA: 'Virginia', WA: 'Washington', WV: 'West Virginia', WI: 'Wisconsin', WY: 'Wyoming'
  };
  // Each state's row and column in the tile map.
  const MAP = [
    'AK .. .. .. .. .. .. .. .. .. ME',
    '.. .. .. .. .. WI .. .. .. VT NH',
    'WA ID MT ND MN IL MI .. NY MA ..',
    'OR NV WY SD IA IN OH PA NJ CT RI',
    'CA UT CO NE MO KY WV VA MD DE ..',
    '.. AZ NM KS AR TN NC SC DC .. ..',
    '.. .. .. OK LA MS AL GA .. .. ..',
    'HI .. .. TX .. .. .. .. FL .. ..'
  ].map(function (r) { return r.split(' '); });
  const TECH = { solar: 'Solar', wind: 'Wind', battery_storage: 'Battery storage' };
  const POLICY = {
    siting_authority: 'Who decides', state_setback_standard: 'State setback', local_preemption: 'Limits on local rules',
    local_opt_out: 'Local opt-out', state_moratorium: 'State moratorium', other: 'Other state rule'
  };
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
    'November', 'December'];

  let data = null;   // state_bills.json
  let law = [];      // state_policies.json

  // ── Helpers ───────────────────────────────────────────────────────────────

  function el(tag, attrs) {
    const node = document.createElement(tag);
    Object.entries(attrs || {}).forEach(function (kv) {
      const k = kv[0], v = kv[1];
      if (v === null || v === undefined || v === false) return;
      if (k === 'text') node.textContent = v;
      else if (k === 'class') node.className = v;
      else if (k.slice(0, 2) === 'on') node.addEventListener(k.slice(2), v);
      else node.setAttribute(k, v === true ? '' : v);
    });
    for (let i = 2; i < arguments.length; i++) append(node, arguments[i]);
    return node;
  }
  function append(node, child) {
    if (child === null || child === undefined || child === false) return;
    if (Array.isArray(child)) { child.forEach(function (c) { append(node, c); }); return; }
    node.appendChild(typeof child === 'object' ? child : document.createTextNode(String(child)));
  }
  const fmt = new Intl.NumberFormat('en-US');
  function n(v) { return fmt.format(v || 0); }
  function plural(k, one, many) { return n(k) + ' ' + (k === 1 ? one : many || one + 's'); }
  function longDate(v) {
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v || '');
    return m ? MONTHS[+m[2] - 1] + ' ' + (+m[3]) + ', ' + m[1] : v || '';
  }
  function stateName(st) { return STATES[st] || st; }
  function web(url, text) {
    return /^https?:\/\//i.test(url || '') ? el('a', { href: url, rel: 'noopener', text: text }) : null;
  }
  function count(rows, test) { return rows.filter(test).length; }
  function card(title, sub) {
    return el('section', { class: 'card' }, el('div', { class: 'card-head' },
      el('div', null, el('h2', { text: title }), sub && el('p', { class: 'card-sub' }, sub))));
  }
  function billsHref(q) {
    const p = new URLSearchParams();
    Object.keys(q).forEach(function (k) { if (q[k]) p.set(k, q[k]); });
    const s = p.toString();
    return '#/bills' + (s ? '?' + s : '');
  }
  function billHref(b) { return '#/bill/' + encodeURIComponent(b.bill_id); }
  function billName(b) { return b.state + ' ' + b.bill_number; }
  function effectTag(b) {
    return el('span', { class: 'effect ' + (b.read === 'yes' ? b.effect : 'unread'), text: b.effect_label });
  }
  function newest(a, b) { return a.last_action_date < b.last_action_date ? 1 : a.last_action_date > b.last_action_date ? -1 : 0; }
  // Where a bill stands, in one short line.
  function standing(b) {
    if (b.outcome === 'law') return b.law_checked ? 'Became law, statute read' : 'Became law';
    if (b.outcome !== 'alive') return b.outcome_label;
    return b.stage === 'introduced' || !b.stage ? 'Alive' : 'Alive, ' + b.stage_label.toLowerCase();
  }

  // ── Overview ──────────────────────────────────────────────────────────────

  function tile(label, value, sub, href) {
    return el('div', { class: 'tile' }, el('span', { class: 'label', text: label }),
      el('span', { class: 'value' }, href ? el('a', { href: href, text: n(value) }) : n(value)),
      el('span', { class: 'sub', text: sub }));
  }

  function board(rows) {
    const stages = ['introduced', 'one_chamber', 'both_chambers', 'law'];
    const order = { law: 0, adopted: 0, alive: 1, unconfirmed: 2, dead: 3 };
    const grid = el('div', { class: 'board' }, el('span', { class: 'colhead', text: 'Effect if passed' }),
      stages.map(function (s) { return el('span', { class: 'colhead', text: data.stages[s].label }); }));
    ['limits', 'conditions', 'eases'].forEach(function (effect) {
      grid.appendChild(el('span', { class: 'rowhead', text: data.effects[effect].label }));
      stages.forEach(function (stage) {
        const hit = rows.filter(function (b) { return b.effect === effect && b.stage === stage; })
          .sort(function (a, b) { return order[a.outcome] - order[b.outcome]; });
        const label = el('span', { class: 'count' }, n(hit.length),
          el('span', { class: 'stage', text: ' ' + data.stages[stage].label.toLowerCase() }));
        grid.appendChild(hit.length ? el('a', {
          class: 'cell', href: billsHref({ effect: effect, stage: stage, size: 'large' }),
          'aria-label': plural(hit.length, 'bill') + ', ' + data.effects[effect].label + ', ' + data.stages[stage].label
        }, label, el('span', { class: 'squares', 'aria-hidden': 'true' }, hit.map(function (b) {
          return el('i', { class: 'sq ' + b.outcome, title: billName(b) + ': ' + b.summary });
        }))) : el('span', { class: 'cell zero' }, label));
      });
    });
    return grid;
  }

  function ranks(items) {
    const top = Math.max.apply(null, items.map(function (i) { return i.k; }).concat(1));
    return el('ul', { class: 'ranks' }, items.map(function (i) {
      const bar = el('i');
      bar.style.width = (100 * i.k / top) + '%';
      return el('li', null, el('a', { href: i.href }, el('span', { class: 'name', text: i.name }),
        el('span', { class: 'num', text: n(i.k) }), el('span', { class: 'track', 'aria-hidden': 'true' }, bar)));
    }));
  }
  function topicRanks(rows, q) {
    return ranks(Object.keys(data.topics).map(function (t) {
      return { name: data.topics[t].label, k: count(rows, function (b) { return b.topic === t; }),
        href: billsHref(Object.assign({ topic: t }, q)) };
    }).filter(function (i) { return i.k; }).sort(function (a, b) { return b.k - a.k; }));
  }
  function briefList(rows) {
    return el('ul', { class: 'plain' }, rows.map(function (b) {
      return el('li', null, el('a', { class: 'billno', href: billHref(b), text: billName(b) }), ' ',
        b.summary || b.title,
        el('p', { class: 'small muted', text: longDate(b.last_action_date) + ': ' + b.last_action }));
    }));
  }

  // The next dates on which bills still alive die unless they pass.
  function deadlines() {
    const by = {};
    data.bills.forEach(function (b) {
      if (b.outcome !== 'alive' || !b.dies_on || b.dies_on < data.as_of) return;
      const d = by[b.dies_on] = by[b.dies_on] || { k: 0, states: {} };
      d.k++; d.states[b.state] = true;
    });
    return Object.keys(by).sort().map(function (day) {
      return { day: day, k: by[day].k, states: Object.keys(by[day].states).sort() };
    });
  }

  function overview() {
    const bills = data.bills;
    const alive = bills.filter(function (b) { return b.outcome === 'alive'; });
    const laws = bills.filter(function (b) { return b.outcome === 'law'; });
    const dead = count(bills, function (b) { return b.outcome === 'dead'; });
    const open = count(bills, function (b) { return b.outcome === 'unconfirmed'; });
    const large = bills.filter(function (b) { return b.scale !== 'small' && b.read === 'yes'; });
    const rest = count(large, function (b) { return b.effect === 'none' || b.effect === 'unclear'; });
    const noStage = count(large, function (b) {
      return !b.stage && ['limits', 'conditions', 'eases'].indexOf(b.effect) >= 0;
    });
    const states = new Set(bills.map(function (b) { return b.state; })).size;
    const next = deadlines();
    const small = bills.length - large.length;
    const undated = alive.length - next.reduce(function (k, d) { return k + d.k; }, 0);

    const boardCard = card('What bills on larger projects would do, and how far they got',
      'Each square is one bill.');
    append(boardCard, [board(large), el('ul', { class: 'key' },
      el('li', null, el('i', { class: 'sq' }), 'Alive, or became law'),
      el('li', null, el('i', { class: 'sq dead' }), 'Failed or died'),
      el('li', null, el('i', { class: 'sq unconfirmed' }), 'Session status not confirmed')),
    el('p', { class: 'map-note note', text: 'Not shown: ' + plural(small, 'bill') + ' on home, rooftop, and other small systems, ' + n(rest) + ' with no direct effect on siting, or none that the ' +
      'official summary makes clear' + (noStage ? ', and ' + n(noStage) + ' that failed on a vote with no stage given' : '') + '.' })]);

    const ends = card('Next deadlines', 'Bills still alive that die on these dates unless they pass.');
    append(ends, next.length ? el('ul', { class: 'plain' }, next.slice(0, 5).map(function (d) {
      return el('li', null, el('strong', { text: longDate(d.day) }), ': ',
        el('a', { href: billsHref({ dies: d.day }), text: plural(d.k, 'bill') }),
        el('p', { class: 'small muted', text: d.states.map(stateName).join(', ') }));
    }).concat(undated ? el('li', { class: 'muted', text: n(undated) + ' more with no confirmed date' }) : [])) : el('p', { class: 'muted', text: 'No confirmed deadline is coming up.' }));

    const topics = card('What the bills are about');
    append(topics, topicRanks(bills, {}));
    const passed = card('Latest to become law');
    append(passed, [briefList(laws.slice().sort(newest).slice(0, 5)),
      el('a', { class: 'more', href: billsHref({ outcome: 'law' }), text: 'See all ' + n(laws.length) })]);
    const latest = card('Latest actions');
    append(latest, briefList(bills.filter(function (b) { return b.last_action_date <= data.as_of; }).sort(newest).slice(0, 6)));

    return el('div', { class: 'stack' },
      el('header', { class: 'page-head' }, el('h1', { text: 'State bills on solar, wind, and storage' }),
        el('p', { class: 'lede', text: 'What each bill would do to siting, how far it got, and when it dies.' })),
      el('div', { class: 'tiles' },
        tile('Bills tracked', bills.length, 'in ' + plural(states, 'state'), '#/bills'),
        tile('Alive', alive.length, 'but only ' + n(count(alive, function (b) { return b.quiet === 'no'; })) + ' had action in the last ' +
          data.quiet_after_days + ' days', billsHref({ outcome: 'alive' })),
        tile('Became law', laws.length, 'as LegiScan reports; ' + n(count(laws, function (b) { return b.law_checked; })) +
          ' confirmed in the statute so far', billsHref({ outcome: 'law' })),
        tile('Failed or died', dead, open ? 'and ' + n(open) + ' neither alive nor dead, because the session’s end is not confirmed' : 'voted down, vetoed, or out of time',
          billsHref({ outcome: 'dead' }))),
      boardCard, el('div', { class: 'grid-2' }, el('div', { class: 'stack' }, ends, passed), el('div', { class: 'stack' }, topics, latest)));
  }

  // ── States ────────────────────────────────────────────────────────────────

  function tally(st) {
    const rows = data.bills.filter(function (b) { return b.state === st; });
    const has = function (f, v) { return count(rows, function (b) { return b[f] === v; }); };
    return { st: st, all: rows.length, alive: has('outcome', 'alive'), law: has('outcome', 'law'),
      dead: has('outcome', 'dead'), open: has('outcome', 'unconfirmed') + has('outcome', 'adopted'),
      limits: has('effect', 'limits'), conditions: has('effect', 'conditions'), eases: has('effect', 'eases') };
  }

  function states() {
    const all = Object.keys(STATES).map(tally);
    const by = {};
    all.forEach(function (t) { by[t.st] = t; });
    const bins = [[1, 4, '1 to 4'], [5, 9, '5 to 9'], [10, 19, '10 to 19'], [20, Infinity, '20 or more']];
    function bin(k) { return bins.findIndex(function (b) { return k >= b[0] && k <= b[1]; }) + 1; }

    const mapCard = card('Bills by state', 'Each state’s latest sessions, including those that have ended. Choose a state for its bills and the law in force.');
    const map = el('div', { class: 'statemap' });
    MAP.forEach(function (row, r) {
      row.forEach(function (st, c) {
        if (st === '..') return;
        const a = el('a', { href: '#/state/' + st, class: 'b' + bin(by[st].all),
          'aria-label': stateName(st) + ': ' + plural(by[st].all, 'bill') }, st, el('b', { text: n(by[st].all) }));
        a.style.gridRow = r + 1; a.style.gridColumn = c + 1;
        map.appendChild(a);
      });
    });
    append(mapCard, [map, el('ul', { class: 'key' }, el('li', null, el('i', { class: 'swatch b0' }), 'No bill found'),
      bins.map(function (b, i) { return el('li', null, el('i', { class: 'swatch b' + (i + 1) }), b[2]); }))]);

    const table = card('States ranked by bills', 'The last three columns count what the bills would do. Bills with no clear effect are counted only under Bills.');
    const cols = [['all', 'Bills'], ['alive', 'Alive'], ['law', 'Law'], ['limits', 'Limits'],
      ['conditions', 'Conditions'], ['eases', 'Eases']];
    append(table, el('div', { class: 'table-wrap scroll', tabindex: '0', role: 'region', 'aria-label': 'States ranked by bills' }, el('table', { class: 'compact' },
      el('thead', null, el('tr', null, el('th', { scope: 'col', text: 'State' }), cols.map(function (c) {
        return el('th', { scope: 'col', class: 'num', text: c[1] });
      }))),
      el('tbody', null, all.filter(function (t) { return t.all; }).sort(function (a, b) {
        return b.all - a.all || stateName(a.st).localeCompare(stateName(b.st));
      }).map(function (t) {
        return el('tr', null, el('td', null, el('a', { href: '#/state/' + t.st, text: stateName(t.st) })),
          cols.map(function (c) { return el('td', { class: 'num', text: n(t[c[0]]) }); }));
      })))));
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'States' })), el('div', { class: 'grid-2' }, mapCard, table));
  }

  function crumbs(href, text, here) {
    return el('nav', { class: 'crumbs', 'aria-label': 'Breadcrumb' }, el('ol', null,
      el('li', null, el('a', { href: href, text: text })), el('li', null, el('span', { 'aria-current': 'page', text: here }))));
  }

  function state(st) {
    if (!STATES[st]) return missing('That state is not in the tracker.', '#/states', 'See every state');
    const t = tally(st);
    const rows = data.bills.filter(function (b) { return b.state === st; });
    const sessions = data.sessions.filter(function (s) { return s.state === st; });
    const rules = law.filter(function (p) { return p.state === st; });
    const bills = card('Bills');
    append(bills, rows.length ? [billTable(rows.slice().sort(newest).slice(0, 10)), rows.length > 10 &&
      el('a', { class: 'more', href: billsHref({ state: st }), text: 'See all ' + n(rows.length) + ' bills' })] :
      el('p', { class: 'muted', text: 'No bill on solar, wind, or storage siting was found in the latest sessions.' }));
    const out = [el('header', { class: 'page-head' }, crumbs('#/states', 'States', stateName(st)), el('h1', { text: stateName(st) }),
      el('p', { class: 'lede' }, !t.all ? 'No bills found. ' : plural(t.all, 'bill') + ': ' + [['alive', t.alive], ['now law', t.law], ['failed or died', t.dead],
        ['not confirmed either way', t.open]].filter(function (x) { return x[1]; }).map(function (x) { return n(x[1]) + ' ' + x[0]; }).join(', ') + '. ',
        el('a', { href: './national-dashboard.html#/state/' + st, text: 'See local restrictions in ' + stateName(st) })))];
    if (rows.length) {
      const topics = card('Topics');
      append(topics, topicRanks(rows, { state: st }));
      const dates = card('Sessions');
      append(dates, sessions.length ? sessionTable(sessions, false) :
        el('p', { class: 'muted', text: 'The session dates are not confirmed yet.' }));
      out.push(el('div', { class: 'grid-2' }, topics, dates));
    }
    const inForce = card('State law in force');
    append(inForce, rules.length ? lawList(rules, false) : el('p', { class: 'muted', text: 'No state siting law is on record.' }));
    return el('div', { class: 'stack' }, out, bills, inForce);
  }

  // ── Bills ─────────────────────────────────────────────────────────────────

  const COLUMNS = [
    ['bill', 'Bill', function (b) { return b.state + ' ' + b.bill_number.replace(/\d+/g, function (d) { return d.padStart(6, '0'); }); }],
    ['what', 'What it would do', null],
    ['topic', 'Topic', function (b) { return b.topic_label; }],
    ['effect', 'Effect on siting', function (b) { return b.effect_label; }],
    ['status', 'Status', function (b) { return standing(b); }],
    ['date', 'Latest action', function (b) { return b.last_action_date; }]
  ];

  // With sort = {by, down, href(by)}, the headers are links that sort.
  function billTable(rows, sort) {
    return el('div', { class: 'table-wrap' }, el('table', { class: 'bills' },
      el('thead', null, el('tr', null, COLUMNS.map(function (c) {
        const on = sort && sort.by === c[0];
        return el('th', { scope: 'col', 'aria-sort': on ? (sort.down ? 'descending' : 'ascending') : null },
          sort && c[2] ? el('button', { type: 'button', onclick: function () { sort.pick(c[0]); }, text: c[1] }) : c[1]);
      }))),
      el('tbody', null, rows.map(function (b) {
        return el('tr', null,
          el('td', null, el('a', { class: 'billno', href: billHref(b), text: billName(b) })),
          el('td', { class: 'what', text: b.summary || b.title }),
          el('td', { text: b.topic_label || '' }), el('td', null, effectTag(b)),
          el('td', { text: standing(b) }), el('td', { class: 'nowrap', text: (b.last_action_date > data.as_of ? 'Scheduled for ' : '') + longDate(b.last_action_date) }));
      }))));
  }

  const TESTS = {
    state: function (b, v) { return b.state === v; },
    topic: function (b, v) { return b.topic === v; },
    effect: function (b, v) { return v === 'unread' ? b.read === 'no' : b.effect === v; },
    outcome: function (b, v) { return b.outcome === v; },
    stage: function (b, v) { return b.stage === v; },
    tech: function (b, v) { return b.technology.split(';').indexOf(v) >= 0; },
    size: function (b, v) { return v === 'large' ? b.scale !== 'small' && b.read === 'yes' : b.scale === v; },
    dies: function (b, v) { return b.outcome === 'alive' && b.dies_on === v; },
    q: function (b, v) {
      const text = [billName(b), stateName(b.state), b.title, b.summary, b.sponsors].join(' ').toLowerCase();
      return v.toLowerCase().split(/\s+/).every(function (w) { return text.indexOf(w) >= 0; });
    }
  };
  function filtered(q) {
    const keys = Object.keys(TESTS).filter(function (k) { return q[k]; });
    const col = COLUMNS.find(function (c) { return c[0] === q.sort && c[2]; }) || COLUMNS[5];
    const down = q.dir ? q.dir === 'down' : col[0] === 'date';
    return {
      by: col[0], down: down,
      rows: data.bills.filter(function (b) { return keys.every(function (k) { return TESTS[k](b, q[k]); }); })
        .sort(function (a, b) {
          const x = col[2](a), y = col[2](b);
          return (x < y ? -1 : x > y ? 1 : 0) * (down ? -1 : 1);
        })
    };
  }

  function bills(q) {
    const used = {};
    data.bills.forEach(function (b) { used[b.state] = true; });
    function labels(o) { return Object.keys(o).map(function (k) { return [k, o[k].label || o[k]]; }); }
    const effects = labels(data.effects);
    if (data.bills.some(function (b) { return b.read === 'no'; })) effects.push(['unread', 'Not yet read']);
    const present = function (field) { return function (o) { return data.bills.some(function (b) { return b[field] === o[0]; }); }; };
    const fields = [
      ['state', 'State', Object.keys(used).sort(function (a, b) { return stateName(a).localeCompare(stateName(b)); })
        .map(function (s) { return [s, stateName(s)]; })],
      ['topic', 'Topic', labels(data.topics)], ['effect', 'Effect on siting', effects],
      ['outcome', 'Status', labels(data.outcomes).filter(present('outcome'))],
      ['stage', 'Furthest stage', labels(data.stages).filter(present('stage'))],
      ['tech', 'Technology', labels(TECH)],
      ['size', 'Project size', [['large', 'Larger projects'], ['small', 'Home, rooftop, and small']]]
    ];
    const results = el('section', { class: 'card', 'aria-live': 'off' });
    const line = el('p', { id: 'resultCount', role: 'status' });
    let shown = ROWS;

    // Filters rewrite the address in place, so a filtered list can be shared
    // and Back leaves the list instead of undoing one filter at a time.
    function change(set) {
      Object.assign(q, set);
      shown = ROWS;
      history.replaceState(null, '', billsHref(q));
      draw();
    }
    function draw() {
      const f = filtered(q);
      line.textContent = plural(f.rows.length, 'bill') + (q.dies ? ' that die on ' + longDate(q.dies) + ' unless they pass' : '');
      results.textContent = '';
      append(results, el('div', { class: 'result-line' }, line, el('a', { href: DOWNLOAD, download: true, text: 'Download every bill (CSV)' })));
      if (!f.rows.length) {
        append(results, el('p', { class: 'muted', text: 'No bill matches these filters. Remove one to see more.' }));
        return;
      }
      append(results, billTable(f.rows.slice(0, shown), { by: f.by, down: f.down, pick: function (by) {
        change({ sort: by, dir: f.by === by ? (f.down ? 'up' : 'down') : (by === 'date' ? 'down' : 'up') });
        const again = results.querySelector('th[aria-sort] button');
        if (again) again.focus();
      } }));
      if (f.rows.length > shown) {
        append(results, el('button', { type: 'button', class: 'more', onclick: function () { shown += ROWS; draw(); },
          text: 'Show ' + n(Math.min(ROWS, f.rows.length - shown)) + ' more' }));
      }
    }
    const form = el('form', { class: 'filters', role: 'search', 'aria-label': 'Filter the bills', onsubmit: function (e) { e.preventDefault(); } },
      el('label', { class: 'field search' }, 'Search', el('input', { type: 'search', name: 'q', value: q.q || '',
        placeholder: 'Bill number, sponsor, or words in the title', oninput: function (e) { change({ q: e.target.value.trim() }); } })),
      fields.map(function (f) {
        const select = el('select', { name: f[0], onchange: function (e) { const s = {}; s[f[0]] = e.target.value; change(s); } },
          el('option', { value: '', text: 'All' }),
          f[2].map(function (o) { return el('option', { value: o[0], text: o[1], selected: q[f[0]] === o[0] }); }));
        return el('label', { class: 'field' }, f[1], select);
      }),
      el('button', { type: 'button', class: 'btn secondary', text: 'Clear filters', onclick: function () { location.hash = '#/bills'; } }));
    draw();
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'Bills' })), el('div', null, form, results));
  }

  function facts(rows) {
    return el('dl', { class: 'facts' }, rows.filter(function (r) { return r[1]; }).map(function (r) {
      return [el('dt', { text: r[0] }), el('dd', null, r[1])];
    }));
  }

  function bill(id) {
    const b = data.bills.find(function (x) { return x.bill_id === id; });
    if (!b) return missing('That bill is not in the tracker.', '#/bills', 'See every bill');
    const read = b.read === 'yes';
    const policy = b.state_policy_id && law.find(function (p) { return p.id === b.state_policy_id; });
    const status = card('Where it stands');
    append(status, facts([['Status', standing(b)], ['In detail', b.status_detail.replace(/\d{4}-\d{2}-\d{2}/g, longDate)],
      ['Furthest stage', b.stage_label], ['Dies unless passed by', longDate(b.dies_on)],
      ['Latest action', (b.last_action_date > data.as_of ? 'Scheduled for ' : '') + longDate(b.last_action_date) + ': ' + b.last_action], ['Session', b.session],
      ['Session dates', web(b.session_source_url, 'Source for the session dates')]]));
    const about = card('What it would do');
    append(about, [facts([['Topic', b.topic_label], ['Effect on siting', effectTag(b)],
      ['Meaning', read ? data.effects[b.effect].means : 'Nobody has read this bill for the tracker yet.'],
      ['Project size', data.scales[b.scale]],
      ['Technology', b.technology.split(';').filter(Boolean).map(function (t) { return TECH[t] || t; }).join(', ')],
      ['Sponsors', b.sponsors.split(';').join(', ')]]),
    read && el('p', { class: 'map-note', text: 'Read from the bill’s official title and summary, not its full text.' })]);
    return el('div', { class: 'stack' },
      el('header', { class: 'page-head' }, crumbs('#/bills', 'Bills', billName(b)), el('h1', { text: stateName(b.state) + ' ' + b.bill_number }),
        b.summary && el('p', { class: 'lede', text: b.summary + '.' }),
        el('p', { class: 'small muted note' }, 'Official title: ' + b.title),
        el('p', { class: 'chips' }, [web(b.bill_url, 'Bill page'), web(b.text_url, 'Bill text'), web(b.legiscan_url, 'LegiScan record')])),
      el('div', { class: 'grid-2' }, status, about),
      policy && append2(card('The law it became'), lawList([policy], false)));
  }
  function append2(node, child) { append(node, child); return node; }

  // ── Sessions ──────────────────────────────────────────────────────────────

  function sessionTable(rows, withState) {
    return el('div', { class: 'table-wrap' }, el('table', null, el('thead', null, el('tr', null,
      withState && el('th', { scope: 'col', text: 'State' }), el('th', { scope: 'col', text: 'Session' }),
      el('th', { scope: 'col', text: 'Begins' }), el('th', { scope: 'col', text: 'Bills die' }),
      el('th', { scope: 'col', class: 'num', text: 'Bills tracked' }), el('th', { scope: 'col', text: 'Source' }))),
    el('tbody', null, rows.map(function (s) {
      return el('tr', null, withState && el('td', null, el('a', { href: '#/state/' + s.state, text: stateName(s.state) })),
        el('td', { text: s.session }), el('td', { class: 'nowrap', text: longDate(s.convened) }),
        el('td', { class: 'nowrap', text: s.bills_die ? longDate(s.bills_die) : 'Not confirmed' }),
        el('td', { class: 'num', text: n(s.bills) }), el('td', null, web(s.source_url, 'Dates')));
    }))));
  }

  function sessions() {
    const live = data.sessions.filter(function (s) { return !s.bills_die || s.bills_die >= data.as_of; })
      .sort(function (a, b) { return (a.bills_die || '9') < (b.bills_die || '9') ? -1 : 1; });
    const over = data.sessions.filter(function (s) { return s.bills_die && s.bills_die < data.as_of; })
      .sort(function (a, b) { return a.bills_die < b.bills_die ? 1 : -1; });
    const now = card('Sessions open or about to begin'), past = card('Sessions that have ended');
    append(now, live.length ? sessionTable(live, true) : el('p', { class: 'muted', text: 'None of the tracked sessions is open.' }));
    append(past, sessionTable(over, true));
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'When bills die' }),
      el('p', { class: 'lede', text: 'A bill that has not passed when its session ends must be introduced again. Some states carry bills over from the first year of a session to the second.' })), now, past);
  }

  // ── State law ─────────────────────────────────────────────────────────────

  function lawList(rows, withState) {
    return el('ul', { class: 'rec-list' }, rows.map(function (p) {
      const more = [['What it means for local governments', p.summary_local], ['What courts have decided', p.summary_courts],
        ['Still open, or changing later', p.summary_open]].filter(function (x) { return x[1]; });
      return el('li', null,
        el('h3', { text: (withState ? stateName(p.state) + ': ' : '') + (POLICY[p.policy_type] || p.policy_type) }),
        el('p', { class: 'rec-text', text: p.summary_law || p.summary }),
        el('p', { class: 'rec-meta' }, p.technology.split(';').map(function (t) { return TECH[t] || t; }).join(', '), '. ',
          web(p.statute_url, p.statute_citation) || p.statute_citation),
        more.length ? el('details', { class: 'rec-more' }, el('summary', { text: 'Show more' }), more.map(function (x) {
          return [el('h4', { text: x[0] }), el('p', { class: 'rec-text', text: x[1] })];
        })) : null);
    }));
  }

  function lawView(q) {
    const list = el('section', { class: 'card' });
    function draw() {
      const rows = law.filter(function (p) { return (!q.state || p.state === q.state) && (!q.type || p.policy_type === q.type); })
        .sort(function (a, b) { return stateName(a.state).localeCompare(stateName(b.state)) || (a.id < b.id ? -1 : 1); });
      const s = new URLSearchParams(Object.entries(q).filter(function (kv) { return kv[1]; })).toString();
      history.replaceState(null, '', '#/law' + (s ? '?' + s : ''));
      list.textContent = '';
      append(list, [el('div', { class: 'result-line' }, el('p', { role: 'status', text: plural(rows.length, 'state rule') })),
        rows.length ? lawList(rows, true) : el('p', { class: 'muted', text: 'No state rule matches these filters.' })]);
    }
    function pick(name, label, options) {
      return el('label', { class: 'field' }, label, el('select', { name: name, onchange: function (e) { q[name] = e.target.value; draw(); } },
        el('option', { value: '', text: 'All' }), options.map(function (o) {
          return el('option', { value: o[0], text: o[1], selected: q[name] === o[0] });
        })));
    }
    const st = Array.from(new Set(law.map(function (p) { return p.state; }))).map(function (s) { return [s, stateName(s)]; })
      .sort(function (a, b) { return a[1].localeCompare(b[1]); });
    draw();
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'State law in force' }),
      el('p', { class: 'lede', text: 'Who decides on solar, wind, and storage projects in each state, and the rules they apply. Each entry was read in the statute.' })),
    el('div', null, el('div', { class: 'filters' }, pick('state', 'State', st), pick('type', 'Kind of rule', Object.entries(POLICY))), list));
  }

  // ── Guide ─────────────────────────────────────────────────────────────────

  function guide() {
    function wordsCard(title, sub, rows) {
      const c = card(title, sub);
      append(c, el('dl', { class: 'words' }, rows.map(function (r) { return [el('dt', { text: r[0] }), el('dd', { text: r[1] })]; })));
      return c;
    }
    function means(o) { return Object.keys(o).map(function (k) { return [o[k].label, o[k].means]; }); }
    const how = card('How a bill gets here');
    append(how, [
      el('p', { class: 'note', text: 'Each week the tracker checks LegiScan’s list of every bill in every state’s latest sessions. A bill is kept when its title, summary, or subjects name solar, wind, or storage together with a siting term such as zoning, setbacks, or permits.' }),
      el('p', { class: 'note', text: 'Two AI readers then sort each bill by its official title and summary, and the second does not see the first one’s answers. If they disagree on the effect, the bill is marked not clear. ' + plural(data.screened_out, 'bill') + ' that only mentioned renewables were left out.' }),
      el('p', { class: 'note', text: 'The effect says what a bill would do if it became law. It is not a prediction that it will pass.' })]);
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'How to read this' })), how,
      wordsCard('Effect on siting', null, means(data.effects)),
      wordsCard('Status', null, [
        ['Alive', 'The session is still open, or the bill carries over to the next year of it. “Alive” does not mean active: many bills sit in committee until the session ends.'],
        ['Became law', 'LegiScan reports the bill as passed into law. “Statute read” means a reader has confirmed it in the law itself.'],
        ['Failed or died', 'The bill was voted down or vetoed, or its session ended before it passed.'],
        ['Session status not confirmed', 'The date when the session’s bills die has not been confirmed from an official source, so the bill is not called alive or dead.'],
        ['Not yet read', 'Nobody has sorted the bill yet. It is never counted as having no effect.']]),
      wordsCard('Topics', 'Each bill has one topic, the one that fits it best.', means(data.topics)));
  }

  function missing(text, href, label) {
    return el('div', { class: 'stack' }, el('header', { class: 'page-head' }, el('h1', { text: 'Not found' })), el('p', { class: 'lede', text: text }),
      el('p', null, el('a', { href: href, text: label })));
  }

  // ── Routing ───────────────────────────────────────────────────────────────

  function route() {
    const m = /^#?\/?([a-z]*)(?:\/([^?]*))?(?:\?(.*))?$/.exec(location.hash) || [];
    const q = Object.fromEntries(new URLSearchParams(m[3] || ''));
    const arg = decodeURIComponent(m[2] || '');
    switch (m[1] || '') {
      case '': return ['overview', 'Overview', overview];
      case 'states': return ['states', 'States', states];
      case 'state': return ['states', stateName(arg.toUpperCase()), function () { return state(arg.toUpperCase()); }];
      case 'bills': return ['bills', 'Bills', function () { return bills(q); }];
      case 'bill': return ['bills', 'Bill', function () { return bill(arg); }];
      case 'sessions': return ['sessions', 'Sessions', sessions];
      case 'law': return ['law', 'State law', function () { return lawView(q); }];
      case 'guide': return ['guide', 'Guide', guide];
      default: return ['', 'Not found', function () { return missing('There is no page at this address.', '#/', 'Go to the overview'); }];
    }
  }

  function render() {
    const r = route();
    const view = document.getElementById('view');
    view.textContent = '';
    view.appendChild(r[2]());
    const h1 = view.querySelector('h1');
    document.title = (r[0] === 'overview' ? '' : h1.textContent + ' | ') + 'Renewable Energy Legislation Tracker';
    document.querySelectorAll('[data-nav]').forEach(function (a) {
      if (a.getAttribute('data-nav') === r[0]) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    document.body.setAttribute('data-ready', 'true');
  }

  function setStatus(text, error) {
    const s = document.getElementById('status');
    s.textContent = text;
    s.className = 'status' + (error ? ' error' : '');
  }

  function initTheme() {
    // The same saved choice as the national dashboard.
    const btn = document.getElementById('themeToggle'), root = document.documentElement;
    const system = window.matchMedia('(prefers-color-scheme: dark)');
    let saved = null;
    try { saved = localStorage.getItem('ro-theme'); } catch (e) { /* storage blocked */ }
    if (saved === 'light' || saved === 'dark') root.setAttribute('data-theme', saved);
    function dark() { return root.getAttribute('data-theme') ? root.getAttribute('data-theme') === 'dark' : system.matches; }
    function label() { btn.setAttribute('aria-label', dark() ? 'Switch to the light theme' : 'Switch to the dark theme'); }
    label();
    system.addEventListener('change', label);
    btn.addEventListener('click', function () {
      const next = dark() ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('ro-theme', next); } catch (e) { /* storage blocked */ }
      label();
    });
  }

  function getJSON(path) {
    return fetch(path).then(function (r) {
      if (!r.ok) throw new Error(path + ' (HTTP ' + r.status + ')');
      return r.json();
    });
  }

  initTheme();
  Promise.all([getJSON(PATHS.bills), getJSON(PATHS.law)]).then(function (r) {
    data = r[0]; law = r[1];
    document.getElementById('asOf').textContent = 'Bills last checked ' + longDate(data.bills_checked_on) + '.';
    setStatus('');
    render();
    window.addEventListener('hashchange', function () {
      render();
      document.getElementById('main').focus({ preventScroll: true });
      window.scrollTo(0, 0);
    });
  }).catch(function (err) {
    document.getElementById('view').textContent = '';
    setStatus('Could not load the bills: ' + err.message + '. Reload the page to try again.', true);
    document.body.setAttribute('data-ready', 'error');
  });
})();
