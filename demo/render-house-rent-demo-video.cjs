const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

async function main() {
  const demoDir = __dirname;
  const htmlPath = path.join(demoDir, 'house-rent-demo-video.html');
  const outputPath = path.join(demoDir, 'HOUSE_RENT_demo_video.webm');

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.goto(`file://${htmlPath.replace(/\\/g, '/')}`);
  await page.waitForFunction(() => typeof window.startHouseRentRecording === 'function');

  const bytes = await page.evaluate(() => window.startHouseRentRecording());
  await browser.close();

  fs.writeFileSync(outputPath, Buffer.from(bytes));
  console.log(outputPath);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
