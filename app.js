/* Battery shop — chrome + interactions.
   كل حاجة متغيرة (الاسم، الأرقام، المؤسس، الشركة) بتتقري من data.js */
(function () {
  var D = window.SITE_DATA || {};
  var S = D.site || {};
  var PH = S.phones || [];
  var NAME = S.name || '';
  var FOUNDER = S.founder || {};
  var COMPANY = S.company || {};
  var GREET = S.greeting || 'سلام عليكم';

  var ICON_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.1-.3 0-.4.1-.5l.4-.5.2-.4v-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.1 5 5 0 0 0 1.1 2.7 11 11 0 0 0 4.2 3.7c1.6.7 2.2.7 2.9.6a2.5 2.5 0 0 0 1.6-1.2 2 2 0 0 0 .1-1.2c-.1-.1-.2-.2-.5-.3z"/></svg>';

  function wa(msg, i) {
    var p = PH[i || 0] || PH[0] || { intl: '' };
    return 'https://wa.me/' + p.intl + '?text=' + encodeURIComponent(msg || GREET);
  }
  function disp(i) { return (PH[i] || {}).disp || ''; }

  function navLinks() {
    var page = (location.pathname.split('/').pop() || 'index.html');
    var items = [{ href: 'index.html', t: 'الرئيسية' }].concat((D.families || []).map(function (f) {
      return { href: f.slug, t: f.title };
    })).concat([{ href: 'brands.html', t: 'الماركات' }]);
    return items.map(function (it) {
      return '<a href="' + it.href + '"' + (it.href === page ? ' aria-current="page"' : '') + '>' + it.t + '</a>';
    }).join('');
  }

  function header() {
    return '<div class="bar"><div class="wrap bar__in">' +
      '<a class="logo" href="index.html" aria-label="' + NAME + '">' +
      '<img class="logo__img" src="logo.png" alt="" width="112" height="38">' +
      '<span class="logo__name">' + NAME + '</span></a>' +
      '<nav class="bar__nav">' + navLinks() + '</nav>' +
      '<span class="bar__sp"></span>' +
      '<a class="iconbtn iconbtn--wa" data-wa href="' + wa(GREET) + '" aria-label="كلّمنا على واتساب">' + ICON_WA + '</a>' +
      '</div></div>';
  }

  function tabbar() {
    return '<div class="tabbar"><div class="tabbar__in">' +
      '<span class="tabbar__lbl">واتساب</span>' +
      '<a class="tabnum" data-direct href="' + wa(GREET, 0) + '">' + ICON_WA + '<b dir="ltr">' + disp(0) + '</b></a>' +
      '<a class="tabnum" data-direct href="' + wa(GREET, 1) + '">' + ICON_WA + '<b dir="ltr">' + disp(1) + '</b></a>' +
      '</div></div>';
  }

  function footer() {
    var social = (S.social || []).map(function (s) {
      return '<div class="frow"><span>' + s.label + '</span><a class="frow__a" href="' + s.url +
        '" target="_blank" rel="noopener"><b>' + s.name + '</b></a></div>';
    }).join('');
    var cols = [
      { h: NAME, items: [['about.html', 'من نحن'], ['partners.html', 'شركات متعاقدة'], ['brands.html', 'الماركات'], ['contact.html', 'كلّمنا']] },
      { h: 'الطلبات', items: [['shipping.html', 'التوصيل والتركيب'], ['policies.html', 'الخصوصية والشروط']] },
      { h: 'المقاسات', items: [['sizes-passenger.html', 'بطاريات ملاكي'], ['sizes-truck.html', 'بطاريات نقل'], ['sizes-moto.html', 'موتوسيكل واسكوتر'], ['sizes-forklift.html', 'كلارك ولودر'], ['sizes-agri.html', 'جرارات'], ['sizes-solar.html', 'طاقة شمسية']] }
    ].map(function (c) {
      return '<div class="fcol"><b class="fcol__h">' + c.h + '</b>' +
        c.items.map(function (it) { return '<a href="' + it[0] + '">' + it[1] + '</a>'; }).join('') + '</div>';
    }).join('');

    return '<footer><div class="wrap">' +
      '<div class="frow"><span>' + NAME + '</span><b>بطاريات لكل أنواع العربيات</b></div>' +
      '<div class="frow"><span>واتساب</span><a class="fnum" data-wa href="' + wa(GREET) + '"><b>رقمين — اختار اللي تحبه</b></a></div>' +
      '<div class="frow"><span>التركيب</span><a class="frow__a" href="partners.html"><b>عند شركة متعاقدة</b></a></div>' +
      '<div class="frow"><span>المكان</span><b>' + (S.city || '') + '، ' + (S.gov || '') + '</b></div>' +
      social +
      '<div class="flinks">' + cols + '</div>' +
      '<p class="fnote">مفيش أسعار منشورة على الموقع، والسعر بيتحدد على واتساب.</p>' +
      '<p class="fcopy">' + NAME + ' — ' + (S.city || '') + '، ' + (S.gov || '') + ' · الصفحات محدّثة ' + (S.updated || '') + '</p>' +
      '<div class="fcredit"><button class="fcredit__btn" type="button" data-foundopen="1">مؤسس الموقع</button></div>' +
      '</div></footer>';
  }

  function waSheet() {
    return '<div class="washeet" id="washeet" hidden>' +
      '<div class="washeet__ov" data-waclose="1"></div>' +
      '<div class="washeet__box" role="dialog" aria-modal="true">' +
      '<div class="washeet__grab"></div>' +
      '<div class="washeet__head"><b>كلّمنا على واتساب</b><span>اختار الرقم اللي تحب تكلّمنا عليه</span></div>' +
      '<a class="washeet__opt" data-waopt="1" href="#">' +
      '<span class="washeet__ic">' + ICON_WA + '</span>' +
      '<span class="washeet__tx"><span class="washeet__n" dir="ltr">' + disp(0) + '</span><span class="washeet__s">واتساب — رقم ١</span></span>' +
      '<span class="washeet__go">افتح</span></a>' +
      '<a class="washeet__opt" data-waopt="2" href="#">' +
      '<span class="washeet__ic">' + ICON_WA + '</span>' +
      '<span class="washeet__tx"><span class="washeet__n" dir="ltr">' + disp(1) + '</span><span class="washeet__s">واتساب — رقم ٢</span></span>' +
      '<span class="washeet__go">افتح</span></a>' +
      '<button class="washeet__close" type="button" data-waclose="1">إلغاء</button>' +
      '</div></div>';
  }

  function founderSheet() {
    return '<div class="washeet" id="foundsheet" hidden>' +
      '<div class="washeet__ov" data-foundclose="1"></div>' +
      '<div class="washeet__box" role="dialog" aria-modal="true">' +
      '<div class="washeet__grab"></div>' +
      '<div class="washeet__head"><b>مؤسس الموقع</b><span>' + (FOUNDER.name || '') + '</span></div>' +
      '<a class="washeet__opt" href="' + wa('سلام عليكم يا أحمد — من موقع ' + NAME) + '">' +
      '<span class="washeet__ic">' + ICON_WA + '</span>' +
      '<span class="washeet__tx"><span class="washeet__n" dir="ltr">' + (FOUNDER.phone_disp || '') + '</span><span class="washeet__s">واتساب — كلّم المؤسس</span></span>' +
      '<span class="washeet__go">افتح</span></a>' +
      '<button class="washeet__close" type="button" data-foundclose="1">إلغاء</button>' +
      '</div></div>';
  }

  function openSheet(href) {
    var msg = GREET;
    try {
      var t = new URL(href, location.href).searchParams.get('text');
      if (t) msg = t;
    } catch (e) {}
    var box = document.getElementById('washeet');
    if (!box) return;
    var a = box.querySelector('[data-waopt="1"]');
    var b = box.querySelector('[data-waopt="2"]');
    if (a) a.setAttribute('href', wa(msg, 0));
    if (b) b.setAttribute('href', wa(msg, 1));
    box.hidden = false;
    document.body.classList.add('wa-open');
  }
  function closeSheet() {
    var box = document.getElementById('washeet');
    if (box) box.hidden = true;
    document.body.classList.remove('wa-open');
  }
  function openFounder() {
    var box = document.getElementById('foundsheet');
    if (!box) return;
    box.hidden = false;
    document.body.classList.add('wa-open');
  }
  function closeFounder() {
    var box = document.getElementById('foundsheet');
    if (box) box.hidden = true;
    document.body.classList.remove('wa-open');
  }

  document.addEventListener('DOMContentLoaded', function () {
    var top = document.getElementById('chrome-top');
    if (top) top.innerHTML = header();
    var bot = document.getElementById('chrome-bottom');
    if (bot) bot.innerHTML = footer();
    document.body.insertAdjacentHTML('beforeend', tabbar());
    document.body.insertAdjacentHTML('beforeend', waSheet());
    document.body.insertAdjacentHTML('beforeend', founderSheet());

    document.addEventListener('click', function (e) {
      var t = e.target;
      if (t.closest('[data-foundopen]')) { e.preventDefault(); openFounder(); return; }
      if (t.closest('[data-waclose]')) { e.preventDefault(); closeSheet(); return; }
      if (t.closest('[data-foundclose]')) { e.preventDefault(); closeFounder(); return; }
      var w = t.closest('[data-wa]');
      if (w) { e.preventDefault(); openSheet(w.getAttribute('href')); return; }
    });

    var form = document.getElementById('ampSearch');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var sel = document.getElementById('ampSel');
        if (sel && sel.value) location.href = sel.value;
      });
    }
  });
})();
