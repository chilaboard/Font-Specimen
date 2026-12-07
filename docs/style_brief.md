# Style brief

## Design tokens

```css
:root{color-scheme:dark;--bg:#0b1220;--panel:#121d2e;--panel2:#19263a;--ink:#f2f5fb;--muted:#a3aec1;--line:#293850;--accent:#998bff;--accent2:#6758e8;--soft:#292647;--green:#26bd85;--orange:#f4a642;--red:#ee6572;--shadow:0 18px 50px #0003;--font:Vazirmatn,"Vazir",Shabnam,"Segoe UI",Tahoma,sans-serif}
[data-theme="light"]{color-scheme:light;--bg:#f3f5fa;--panel:#fff;--panel2:#f7f8fc;--ink:#182238;--muted:#718097;--line:#e1e6ef;--accent:#6255df;--accent2:#594bd0;--soft:#efedff;--shadow:0 15px 40px #23345a13}
```

## Theme and direction

- Initial document: `<html lang="fa" dir="rtl" data-theme="dark">`.
- Theme toggle: `#themeBtn`; click reads `document.documentElement.dataset.theme`, swaps `dark`/`light`, updates the attribute and button glyph (moon/sun). Theme is not written to storage.
- Logical properties support RTL (`margin-inline-*`, `inset-inline-*`, `border-inline-start`, `padding-inline`); document flow is RTL. English fields, tables, and quiz content explicitly use `direction:ltr` where appropriate. Table cells may carry `.ltr` or `.rtl`.

## Page skeleton (text stripped)

```html
<div id="appFrame">
 <main class="shell">
  <header class="header">
   <div class="identity"><div class="brand-cluster"><div id="brandLogo" class="logo"><img></div><span></span></div>
    <div class="titles"><h1></h1><p></p><a class="brand-link" href="__APP_BRAND_URL__"></a></div>
   </div>
   <div class="actions"><button id="themeBtn" class="btn"></button><button id="previewBtn" class="btn"></button>
    <div class="links-wrap"><button id="linksBtn" class="btn"></button><div id="linksMenu" class="links-menu hidden"><a></a></div></div>
   </div>
  </header>
  <nav class="nav"><button class="tab active"></button><button class="tab"></button><button class="tab"></button><button class="tab"></button></nav>
  <section id="flash" class="view active"><div class="panel"><div class="section-head"><h2></h2><span class="tool-count"></span></div><div class="toolbar"><select class="field"></select><input class="field search"><button class="btn"></button><div class="view-switch"><button class="btn"></button><button class="btn"></button></div></div><div class="toolbar"><select class="field"></select><div class="progress"><i></i></div></div><div id="groupNote"></div><div id="cardsOutput"></div></div></section>
  <section id="leitner" class="view"><div class="panel"><div class="section-head"><h2></h2><span class="muted"></span></div><p class="muted"></p><div id="leitnerBoxes" class="level-grid"></div><div id="leitnerDetail"><div id="leitnerChallenge" class="leitner-challenge"><div class="challenge-meta"><span class="muted"></span><span class="badge"></span></div><h3></h3><div></div><div class="challenge-actions"><button class="btn primary"></button><button class="btn"></button></div><p class="muted challenge-hint"></p><p class="challenge-result"></p></div></div></div></section>
  <section id="quiz" class="view"><div class="panel"><div class="section-head"><h2></h2><span class="badge"></span></div><p class="muted"></p><div class="level-grid"><button class="level"><strong></strong><span class="muted"></span></button></div><div class="quiz-area"><div class="empty"></div></div></div></section>
  <section id="stats" class="view"><div class="panel"><div class="section-head"><h2></h2><div class="row"><button class="btn"></button><button class="btn"></button><label class="btn"><input></label><button class="btn"></button></div></div><div class="stats"><div class="stat"><small></small><strong></strong></div></div><div class="charts"><div class="panel"><h3></h3><div class="donut-row"><svg class="donut"></svg><div class="legend"></div></div></div><div class="panel"><h3></h3><svg class="chart"></svg><div class="chart-legend"></div></div></div></div></section>
 </main>
 <footer></footer>
 <div id="linksModal" class="modal"><div class="modal-box"><div class="close-row"><button class="btn"></button></div><h2></h2><div class="link-list"><a></a></div></div></div>
 <div id="toast" class="toast"></div>
</div>
```

## Component CSS (trimmed, declarations retained)

```css
.header{display:flex;align-items:center;justify-content:space-between;gap:12px;max-width:1200px;margin-inline:auto;background:var(--panel);border:1px solid var(--line);padding:16px 20px;border-radius:22px;box-shadow:var(--shadow)}
.brand-cluster{display:flex;align-items:center;gap:5px;min-width:0;flex:0 0 auto}.titles{display:block;min-width:0;line-height:1.45}.titles h1{font-size:21px;margin:0;line-height:1.4}.titles p{display:block;margin:2px 0;color:var(--muted);font-size:13px}.brand-link{display:block;font-size:12px;color:var(--accent);text-decoration:none}.logo{width:58px;height:58px;flex:0 0 58px;display:grid;place-items:center;font-size:38px;line-height:1}.actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-inline-start:auto}
.links-wrap{position:relative;display:inline-flex;align-items:center}.links-menu{position:absolute;top:calc(100% + 8px);inset-inline-start:0;z-index:20;min-width:190px;padding:7px;background:var(--panel);border:1px solid var(--line);border-radius:13px;box-shadow:var(--shadow);display:grid;gap:3px}.links-menu.hidden{display:none}.links-menu a{padding:9px 11px;border-radius:9px;text-decoration:none;white-space:nowrap}.links-menu a:hover{background:var(--panel2);color:var(--accent)}
.btn,.tab,.chip{border:1px solid var(--line);background:var(--panel2);border-radius:12px;padding:9px 13px;font-weight:650}.btn:hover,.tab:hover,.chip:hover{border-color:var(--accent)}.btn.primary,.tab.active{background:var(--accent2);color:#fff;border-color:transparent}.btn.icon{padding:9px 11px}
.nav{display:flex;gap:8px;overflow:auto;padding:15px 0}.tab{white-space:nowrap}.view{display:none}.view.active{display:block}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:20px;margin-bottom:16px}.data-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(245px,1fr));gap:12px}.data-card{display:flex;flex-direction:column;overflow:hidden;overflow-wrap:break-word;word-break:break-word;border:1px solid var(--line);background:var(--panel2);border-radius:16px;padding:15px;min-width:0}
.field{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:11px;padding:10px 13px}.search{flex:1;min-width:110px}.toolbar{display:flex;gap:9px;align-items:center;flex-wrap:wrap;margin:16px 0}
.chip{font-size:13px;padding:7px 11px}.chip.active{background:var(--soft);color:var(--accent);border-color:var(--accent)}.badge{ /* class used for compact status labels; no dedicated badge rule in source */ }
.bookmark{border:1px solid var(--line);border-radius:10px;background:var(--panel2);padding:5px 9px;font-size:19px}.bookmark.saved{color:#ffca45;background:#463b1d;border-color:#9b7927}
.modal{position:fixed;inset:0;background:#050912a8;display:none;align-items:center;justify-content:center;padding:18px;z-index:10}.modal.open{display:flex}.modal-box{width:min(480px,100%);background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:22px;box-shadow:var(--shadow)}.link-list{display:grid;gap:8px}.link-list a{padding:12px;border-radius:11px;background:var(--panel2);text-decoration:none}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--panel2);border:1px solid var(--line);padding:10px 16px;border-radius:12px;display:none;z-index:12}
.empty{padding:26px;text-align:center;color:var(--muted)}footer{text-align:center;color:var(--muted);padding:18px;font-size:12px}
.data-table-wrap{overflow:auto;border:1px solid var(--line);border-radius:13px}.data-card .example,.data-card .note{max-height:120px;overflow-y:auto;line-height:1.5}
```

## Motion and responsive behavior

- Flash card flip: `.flip-inner` transitions `transform .55s`; `.flipped` rotates Y by 180 degrees. Progress width transitions `.25s`; quiz input focus transition is `.15s` for border and shadow.
- Container queries at 640/650/500px: toolbar wraps; search/select take full width; card grids shrink; tables switch to compact or stacked card rows; Leitner boxes tighten; challenge padding reduces.
- At container width 640px: shell padding 12px, header stacks vertically, controls become flexible, logo/title shrink, answers and charts become one column, panels and flashcards shrink.
- At viewport width 700px `#previewBtn` is hidden. Mobile preview sets `html[data-preview=mobile] #appFrame` max-width 420px with border, rounded corners, shadow, and clipped overflow. Layout uses container queries on `#appFrame`.
- No custom scrollbar styling or `@keyframes` animation rules found.

## Persistence naming

- Storage key pattern: `fc_${APP_ID}_data` (empty when `APP_ID` is empty); version constant `STORE_VERSION=2`.
- Helpers: `readStore()` loads and validates JSON; `snapshot()` builds persisted state; `persist()` writes `JSON.stringify(snapshot())` to localStorage.
- Snapshot sections include `app_id`, `version`, `leitner`, `quiz.scores`, `bookmarks`, and `stats` (`reviewed`, `activityLog`, `firstSeen`).
