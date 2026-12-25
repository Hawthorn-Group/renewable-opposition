// The legislation tracker (legislation-tracker.html). Every figure is checked
// against the published file, so a build that changes the data keeps passing.
'use strict';
const { test, expect, processed } = require('./fixtures');
const AxeBuilder = require('@axe-core/playwright').default;

const FILE = '/legislation-tracker.html';
const DATA = processed('state_bills.json');
const BILLS = DATA.bills;
const fmt = k => new Intl.NumberFormat('en-US').format(k);
const count = test => BILLS.filter(test).length;
const name = b => `${b.state} ${b.bill_number}`;

async function open(page, hash) {
  await page.goto('about:blank');
  await page.goto(FILE + hash);
  await expect(page.locator('body')).toHaveAttribute('data-ready', 'true');
}
const total = page => page.locator('#resultCount');
const said = k => new RegExp(`^${fmt(k)} bills?\\b`);

test.use({ reducedMotion: 'reduce' });

test('every view loads clean, passes axe and fits a phone', async ({ page }) => {
  test.setTimeout(180000);
  const busiest = Object.entries(BILLS.reduce((a, b) => ({ ...a, [b.state]: (a[b.state] || 0) + 1 }), {}))
    .sort((a, b) => b[1] - a[1])[0][0];
  for (const hash of ['#/', '#/states', `#/state/${busiest}`, '#/state/WY', '#/bills', `#/bill/${BILLS[0].bill_id}`,
    '#/sessions', '#/law', '#/guide']) {
    await page.setViewportSize({ width: 1280, height: 900 });
    await open(page, hash);
    await page.waitForTimeout(300); // the view's fade-in, which axe would read as low contrast
    const axe = await new AxeBuilder({ page }).analyze();
    expect(axe.violations.filter(v => ['critical', 'serious'].includes(v.impact))
      .map(v => `${hash} ${v.id}: ${v.nodes[0].target} ${v.nodes[0].failureSummary}`)).toEqual([]);
    await page.setViewportSize({ width: 375, height: 800 });
    expect(await page.evaluate(() => document.documentElement.scrollWidth), hash).toBeLessThanOrEqual(375);
  }
  expect(page.consoleErrors).toEqual([]);
});

test('the overview counts equal the published bills', async ({ page }) => {
  await open(page, '#/');
  const tile = label => page.locator('.tile').filter({ has: page.locator('.label', { hasText: label }) }).locator('.value');
  await expect(tile('Bills tracked')).toHaveText(fmt(BILLS.length));
  await expect(tile('Alive')).toHaveText(fmt(count(b => b.outcome === 'alive')));
  await expect(tile('Became law')).toHaveText(fmt(count(b => b.outcome === 'law')));
  await expect(tile('Failed or died')).toHaveText(fmt(count(b => b.outcome === 'dead')));

  // A cell of the board opens the bills it counts.
  const limits = count(b => b.effect === 'limits' && b.stage === 'introduced' && b.scale !== 'small');
  const cell = page.locator('.board a.cell').first();
  await expect(cell.locator('.sq')).toHaveCount(limits);
  await cell.click();
  await expect(total(page)).toHaveText(said(limits));
});

test('filters narrow the list, stay in the address, and open a bill', async ({ page }) => {
  await open(page, '#/bills');
  await expect(total(page)).toHaveText(said(BILLS.length));
  const one = BILLS.find(b => b.outcome === 'dead' && b.topic && b.effect);
  await page.selectOption('select[name=state]', one.state);
  await page.selectOption('select[name=topic]', one.topic);
  const both = count(b => b.state === one.state && b.topic === one.topic);
  await expect(total(page)).toHaveText(said(both));
  expect(page.url()).toContain(`state=${one.state}`);
  await page.reload();
  await expect(total(page)).toHaveText(said(both));
  await page.fill('input[name=q]', one.bill_number);
  await page.getByRole('link', { name: name(one), exact: true }).click();
  await expect(page.locator('h1')).toContainText(one.bill_number);
  await expect(page.getByRole('link', { name: 'LegiScan record' })).toHaveAttribute('href', one.legiscan_url);
  await page.goBack();
  await expect(total(page)).toHaveText(said(1));
});

test('a bill nobody has read says so, and hostile text stays text', async ({ page }) => {
  const copy = JSON.parse(JSON.stringify(DATA));
  Object.assign(copy.bills[0], { read: 'no', topic: '', topic_label: '', effect: '', effect_label: 'Not yet read',
    scale: '', summary: '', title: '<img src=x onerror=alert(1)>', bill_url: 'javascript:alert(1)' });
  await page.route('**/state_bills.json', r => r.fulfill({ json: copy }));
  await open(page, `#/bill/${copy.bills[0].bill_id}`);
  await expect(page.locator('#view')).toContainText('Not yet read');
  await expect(page.locator('#view')).toContainText('<img src=x');
  expect(await page.locator('#view img').count()).toBe(0);
  expect(await page.locator('a[href^="javascript"]').count()).toBe(0);
  await open(page, '#/bills?effect=unread');
  await expect(total(page)).toHaveText(said(1));
});

test('a data file that does not load says what failed', async ({ page }) => {
  await page.route('**/state_bills.json', r => r.fulfill({ status: 404, body: '' }));
  await page.goto(FILE);
  await expect(page.locator('#status')).toContainText('Could not load the bills');
});
