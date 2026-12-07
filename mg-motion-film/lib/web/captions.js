// 字幕疊層：每格由 t 決定，確定性，可直接用於 renderAt。
// 用法：
//   const cap = MGCaptions.create(document.body, { width:1080, height:1920 });
//   cap.setCues([{ t0:0, t1:2, text:'為什麼會有四季？', hook:true }, ...]);
//   window.renderAt = (t) => { ...; cap.at(t); };
// 字幕放在安全區（距底 400 px），hook 字幕較大且置中偏上。
window.MGCaptions = {
  create(root, { width = 1080, height = 1920, font = '"Noto Sans TC","PingFang TC",sans-serif', color = '#fff', stroke = '#000' } = {}) {
    const el = document.createElement('div');
    el.style.cssText = `position:absolute;left:60px;right:60px;text-align:center;font:900 64px/1.25 ${font};` +
      `color:${color};-webkit-text-stroke:10px ${stroke};paint-order:stroke fill;pointer-events:none;z-index:9999;` +
      `bottom:${400}px;white-space:pre-wrap;`;
    root.appendChild(el);
    let cues = [];
    return {
      setCues(c) { cues = c; },
      at(t) {
        const c = cues.find((x) => t >= x.t0 && t < x.t1);
        if (!c) { el.style.opacity = 0; return; }
        const k = Math.min(1, (t - c.t0) / 0.12);              // 0.12 s 彈入
        const s = c.hook ? 1.5 : 1;
        el.textContent = c.text;
        el.style.opacity = 1;
        el.style.transform = `scale(${s * (0.85 + 0.15 * (1 - Math.pow(1 - k, 3)))})`;
        el.style.bottom = (c.hook ? height * 0.5 : 400) + 'px';
      },
    };
  },
};
