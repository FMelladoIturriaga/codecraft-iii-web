const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const u = 'file:///mnt/project-files/codecraft_iii/pagina/index.html';
  let p = await b.newPage({ viewport:{width:1440,height:900}, deviceScaleFactor:+(process.env.DSF||1) });
  await p.goto(u); await p.waitForTimeout(600);
  await p.screenshot({ path: (process.env.OUT||'/tmp')+'/pagina_pc.png', fullPage:true });
  p = await b.newPage({ viewport:{width:390,height:844}, deviceScaleFactor:+(process.env.DSF||1) });
  await p.goto(u); await p.waitForTimeout(600);
  await p.screenshot({ path: (process.env.OUT||'/tmp')+'/pagina_celular.png', fullPage:true });
  await b.close();
})();
