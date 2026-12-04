// Node 18+: check several domains with the free REST API.
const r = await fetch("https://domainintelligence.mooninc.ai/api/v1/check?domain=moonlaunch.com,moonlaunch.ai");
for (const d of (await r.json()).results) console.log(d.domain, d.status, d.offers?.[0]?.first_year ?? "");
