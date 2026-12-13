/* BF 2026: the 197 checkout (/black-friday-197/, CartFlows step 49639, now a draft) is closed. Instead of the 404, visitors get a standalone "offer ended" page with a WhatsApp button to sales. Product 49620 stays private; product 49621 is untouched. */
add_action('template_redirect', function () {
    if (!is_404()) return;
    $path = trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    if ($path !== 'black-friday-197') return;
    /* close the page-optimizer output buffers so its passive-CSS rewrite does not touch this standalone page */
    while (ob_get_level() > 0) { ob_end_clean(); }
    status_header(200);
    nocache_headers();
    header('Content-Type: text/html; charset=utf-8');
    echo <<<'ENDEDPAGE'
<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>המבצע הסתיים · סייקלס טריידינג</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800&display=swap');
html.ct-ended-on,html.ct-ended-on body{overflow:hidden!important}
#ct-ended{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:16px;
  background:rgba(8,18,11,.72);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);font-family:'Heebo',sans-serif;direction:rtl}
#ct-ended .card{width:100%;max-width:460px;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.35);text-align:center}
#ct-ended .top{background:#0c1a10;color:#fff;padding:26px 24px 22px}
#ct-ended .kick{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.02em;color:#0c1a10;background:#c9ed8a;border-radius:999px;padding:4px 12px}
#ct-ended h2{margin:14px 0 0;font-size:32px;line-height:1.15;font-weight:800;color:#fff}
#ct-ended .body{padding:22px 24px 24px;color:#26332b}
#ct-ended p{margin:0 0 10px;font-size:17px;line-height:1.55}
#ct-ended p.sub{color:#5b6b62;font-size:15px;margin-bottom:20px}
#ct-ended .wa{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;box-sizing:border-box;min-height:54px;padding:12px 18px;
  border-radius:12px;background:#25d366;color:#fff!important;font-size:18px;font-weight:700;text-decoration:none!important;transition:filter .15s}
#ct-ended .wa:hover{filter:brightness(.95)}
#ct-ended .wa svg{width:24px;height:24px;flex:0 0 auto}
#ct-ended .home{display:inline-block;margin-top:14px;font-size:15px;color:#3f5a48!important;text-decoration:underline!important}
@media (max-width:420px){#ct-ended h2{font-size:28px}#ct-ended p{font-size:16px}}

html,body{margin:0;background:#0c1a10}</style></head><body>
<div id="ct-ended" role="dialog" aria-modal="true" aria-labelledby="ct-ended-h">
  <div class="card">
    <div class="top">
      <span class="kick">בלאק פריידי 2026</span>
      <h2 id="ct-ended-h">המבצע הסתיים</h2>
    </div>
    <div class="body">
      <p>תודה לכל מי שהצטרף אלינו. ההצטרפות לחודש בקהילה ב-197 ₪ כבר לא זמינה.</p>
      <p class="sub">יש לכם שאלה או שתרצו לשמוע מה אפשר לעשות עכשיו? צוות המכירות שלנו זמין בוואטסאפ.</p>
      <a class="wa" href="https://wa.me/972533439804?text=%D7%94%D7%99%D7%99%2C%20%D7%94%D7%92%D7%A2%D7%AA%D7%99%20%D7%9E%D7%A2%D7%9E%D7%95%D7%93%20%D7%94%D7%97%D7%95%D7%93%D7%A9%20%D7%91%D7%A7%D7%94%D7%99%D7%9C%D7%94%20%D7%A9%D7%9C%20%D7%94%D7%91%D7%9C%D7%90%D7%A7%20%D7%A4%D7%A8%D7%99%D7%99%D7%93%D7%99%20%D7%95%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%A2%D7%96%D7%A8%D7%94" target="_blank" rel="noopener">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2l-.5-.3z"/></svg>
        דברו איתנו בוואטסאפ
      </a>
      <a class="home" href="https://cyclestrading-course.com/">לאתר סייקלס טריידינג</a>
    </div>
  </div>
</div>
</body></html>
ENDEDPAGE;
    exit;
}, 1);
