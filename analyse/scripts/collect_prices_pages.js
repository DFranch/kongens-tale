// Renders the two bookmaker pages that have no plain feed and saves what they show. Called by collect_prices.py.
// Usage: node scripts/collect_prices_pages.js OUT.json
const { chromium } = require('playwright')
const fs = require('fs')
const MERKUR = 'https://sports2.merkurbets.dk/da/tournament-location/s%C3%A6rlige-begivenheder/34/danmark/56/kongens-nyt%C3%A5rstale-2026-'
const GROUPS = ['favoritter/320472389731524608', 'danskerne-og-samfundet/320473483614396416',
  'verden/320472933324857344', 'natur-og-teknologi/320473749450432512']
const LEOVEGAS = 'https://www.leovegas.dk/betting/kongens-nytaarstale#/league/6062/futures'

async function leovegas(browser) {
  const page = await browser.newPage({ locale: 'da-DK' })
  const reply = page.waitForResponse(async r => r.url().includes('goldrush.llc') && r.url().includes('groupIds=6062') &&
    r.status() === 200 && (await r.text()).length > 1000, { timeout: 60000 })
  await page.goto(LEOVEGAS, { timeout: 60000 })
  return (await reply).json()
}

async function merkur(browser) {
  const pages = []
  for (const group of GROUPS) {
    const page = await browser.newPage({ locale: 'da-DK' })
    await page.goto(MERKUR + group, { timeout: 60000 })
    await page.waitForFunction(() => /2026\.12\.31\.[^\n]*\n[\s\S]*\d\.\d\d[\s\S]*KUPON/.test(document.body.innerText), null, { timeout: 30000 })
    await page.waitForTimeout(1500)
    pages.push({ url: page.url(), text: await page.evaluate(() => document.body.innerText) })
    await page.close()
  }
  return pages
}

(async () => {
  const browser = await chromium.launch()
  const out = {}
  await Promise.all([['leovegas', leovegas], ['merkur', merkur]].map(async ([name, read]) => {
    try { out[name] = await read(browser) } catch (e) { console.error(`${name}: ${e.message.split('\n')[0]}`) }
  }))
  await browser.close()
  fs.writeFileSync(process.argv[2], JSON.stringify(out))
})()
