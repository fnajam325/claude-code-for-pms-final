const {chromium} = require('playwright');
const {spawn} = require('child_process');
const [html, out] = process.argv.slice(2);
const FPS = 30, DUR = 45;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  await p.goto('file://' + html);
  await p.waitForTimeout(300);
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', out], {stdio: ['pipe', 'inherit', 'inherit']});
  for (let f = 0; f < FPS * DUR; f++) {
    await p.evaluate(t => setTime(t), f / FPS);
    const buf = await p.screenshot({type: 'jpeg', quality: 92});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('frames done');
})();
