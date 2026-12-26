/* Site logic: contacts, booking, login, payments, cabinet, lessons, admin.
   Without settings (window.TT_CONFIG) the pages keep working as a demo. */
(function () {
  var cfg = window.TT_CONFIG || {};
  var on = Boolean(cfg.supabaseUrl && cfg.supabaseKey);
  var sbPromise = null;

  function isBonus(l) { return /^(бонус|медитация)/i.test((l && l.title) || ''); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement('script');
      s.src = src; s.onload = resolve; s.onerror = function () { reject(new Error('Не удалось загрузить скрипт')); };
      document.head.appendChild(s);
    });
  }

  function sb() {
    if (!on) return Promise.reject(new Error('Сервис ещё не подключён'));
    if (!sbPromise) {
      sbPromise = (window.supabase ? Promise.resolve() : loadScript('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.js')).then(function () {
        return window.supabase.createClient(cfg.supabaseUrl, cfg.supabaseKey, { auth: { persistSession: true, detectSessionInUrl: true } });
      });
    }
    return sbPromise;
  }

  function session() {
    return sb().then(function (c) { return c.auth.getSession(); }).then(function (r) { return r.data.session; });
  }

  // First visit source (TikTok, Instagram) for statistics -------------------
  var utm = {};
  try {
    var q = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content'].forEach(function (k) { if (q.get(k)) utm[k] = q.get(k); });
    if (!q.get('utm_source')) {
      var ref = '';
      try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
      var ua = navigator.userAgent || '';
      var known = [['tiktok', /tiktok|musical_ly|BytedanceWebview/i], ['instagram', /instagram/i], ['facebook', /facebook|fb\.|FBAN|FBAV/i],
        ['telegram', /t\.me|telegram/i], ['youtube', /youtube|youtu\.be/i], ['google', /google\./i]];
      for (var i = 0; i < known.length; i++) if (known[i][1].test(ref) || (i < 3 && known[i][1].test(ua))) { utm.utm_source = known[i][0]; break; }
      if (!utm.utm_source && ref && ref !== location.hostname) utm.utm_source = 'other';
    }
    var saved = JSON.parse(localStorage.getItem('tt_utm') || '{}');
    if (q.get('utm_source') || (!saved.utm_source && utm.utm_source)) localStorage.setItem('tt_utm', JSON.stringify(utm));
    else utm = saved;
  } catch (e) {}
  var source = (utm.utm_source || 'direct').toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 20) || 'direct';

  function api(path, body, token) {
    var h = { 'content-type': 'application/json' };
    if (token) h.authorization = 'Bearer ' + token;
    return fetch(path, { method: 'POST', headers: h, body: JSON.stringify(body) }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) {
        if (!r.ok || d.ok === false) throw new Error(d.error || 'Что-то пошло не так. Попробуйте ещё раз.');
        return d;
      });
    });
  }

  var TT = {
    on: on,
    esc: esc,
    sb: sb,
    session: session,
    giftUrl: function () { return cfg.bot ? 'https://t.me/' + cfg.bot + '?start=gift_' + source : null; },
    lead: function (d) { return api('/api/lead', { name: d.name, email: d.email, source: source, utm: utm }); },
    booking: function (d) {
      return (on ? session().catch(function () { return null; }) : Promise.resolve(null)).then(function (s) {
        d.source = source;
        return api('/api/booking', d, s && s.access_token);
      });
    },
    pay: function (d) {
      d.source = source;
      return (on ? session().catch(function () { return null; }) : Promise.resolve(null)).then(function (s) {
        return api('/api/pay', d, s && s.access_token);
      }).then(function (r) {
        if (r.redirect) { location.href = r.redirect; return; }
        var f = document.createElement('form');
        f.method = 'POST'; f.action = r.action; f.acceptCharset = 'utf-8'; f.style.display = 'none';
        Object.keys(r.fields).forEach(function (k) {
          var v = r.fields[k];
          (Array.isArray(v) ? v : [v]).forEach(function (x) {
            var i = document.createElement('input');
            i.type = 'hidden'; i.name = Array.isArray(v) ? k + '[]' : k; i.value = x;
            f.appendChild(i);
          });
        });
        document.body.appendChild(f);
        f.submit();
      });
    },
    emailLogin: function (email, name) {
      return sb().then(function (c) {
        return c.auth.signInWithOtp({ email: email, options: { emailRedirectTo: location.origin + '/kabinet', data: { name: name || '' } } });
      }).then(function (r) { if (r.error) throw new Error('Не удалось отправить письмо. Проверьте адрес и попробуйте ещё раз.'); });
    },
    // Opens the bot with a secret code and waits: after «Да, войти» in Telegram this browser signs in by itself.
    tgLogin: function (btn) {
      if (!cfg.bot) return;
      var a = new Uint8Array(10), n;
      try { crypto.getRandomValues(a); n = Array.prototype.map.call(a, function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); } catch (e) { location.href = 'https://t.me/' + cfg.bot + '?start=login'; return; }
      var url = 'https://t.me/' + cfg.bot + '?start=login_' + n;
      var st = document.getElementById('tgwait');
      if (!st) {
        st = document.createElement('div'); st.id = 'tgwait'; st.setAttribute('role', 'status');
        st.style.cssText = 'margin-top:12px;padding:14px 16px;border-radius:16px;background:#F3EEFC;color:#4A2F8A;font-weight:600;font-size:15px;line-height:1.45';
        var anchor = btn || document.querySelector('[data-quick]');
        if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(st, anchor.nextSibling); else document.body.appendChild(st);
      }
      st.innerHTML = 'Откроется Telegram. Нажмите там «Старт», потом «Да, войти» и вернитесь сюда, вход произойдёт сам.<br><a href="' + url + '" target="_blank" rel="noopener" style="color:#6A3FD0">Telegram не открылся? Нажмите здесь</a>';
      var tries = 0, busy = false, stop = false;
      function poll() {
        if (stop || busy) return;
        if (++tries > 300) { st.textContent = 'Время ожидания вышло. Нажмите «Войти через Telegram» ещё раз.'; stop = true; return; }
        busy = true;
        api('/api/login/poll', { n: n }).then(function (r) {
          busy = false;
          if (!r.hash) return;
          stop = true;
          st.textContent = 'Входим…';
          return sb().then(function (c) { return c.auth.verifyOtp({ token_hash: r.hash, type: 'magiclink' }); }).then(function (v) {
            if (v && v.error) throw v.error;
            var next = new URLSearchParams(location.search).get('next') || 'kabinet';
            location.replace('/' + next.replace(/^\/+/, '').replace(/^https?:.*/, 'kabinet'));
          });
        }).catch(function () { busy = false; });
      }
      var timer = setInterval(function () { if (stop) clearInterval(timer); else poll(); }, 2000);
      document.addEventListener('visibilitychange', function () { if (!document.hidden) poll(); });
      // The app link opens Telegram and leaves this page in place, so it can finish the sign-in.
      location.href = 'tg://resolve?domain=' + encodeURIComponent(cfg.bot) + '&start=login_' + n;
    },
    signOut: function () {
      return sb().then(function (c) { return c.auth.signOut(); }).then(function () { location.href = '/'; });
    },
  };
  window.TT = TT;

  // Links and header -------------------------------------------------------
  try {
    if (cfg.supabaseUrl && !sessionStorage.getItem('tt_v') && !/^(kabinet|admin|urok)/.test(location.pathname.replace(/^\//, ''))) {
      sessionStorage.setItem('tt_v', '1');
      fetch('/api/visit', { method: 'POST', headers: { 'content-type': 'application/json' }, keepalive: true,
        body: JSON.stringify({ source: source, page: location.pathname, utm: utm }) }).catch(function () {});
    }
  } catch (e) {}

  document.addEventListener('DOMContentLoaded', function () {
    var gift = TT.giftUrl();
    if (gift) document.querySelectorAll('[data-tg-gift]').forEach(function (a) { a.href = gift; a.target = '_blank'; a.rel = 'noopener'; });
    var page = document.body.getAttribute('data-page');
    if (!on) {
      var hold = document.getElementById(page === 'urok' ? 'ubox' : page === 'admin' ? 'abox' : '');
      if (hold) hold.innerHTML = '<div class="card2" style="padding:28px"><strong>Скоро здесь будут уроки</strong><p style="margin:8px 0 0;color:#5A4756">Эта часть заработает после подключения школы.</p></div>';
      return;
    }
    var t = new URLSearchParams(location.search).get('t');
    var ready = t ? sb().then(function (c) {
      var q = new URLSearchParams(location.search); q.delete('t'); history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '') + location.hash);
      return c.auth.verifyOtp({ token_hash: t, type: 'magiclink' });
    }).catch(function () {}) : Promise.resolve();
    ready.then(go);
  });

  function go() {
    var page = document.body.getAttribute('data-page');
    session().then(function (s) {
      if (!s) return;
      document.querySelectorAll('#mmenu a[href="reyestratsiia.html"]').forEach(function (a) { a.remove(); });
      document.querySelectorAll('a.login, a[href="kabinet.html"], a[href="/kabinet"]').forEach(function (a) {
        if (a.closest('.apphead')) return;
        if (/Войти/.test(a.textContent)) a.textContent = 'Кабинет';
      });
    }).catch(function () {});
    if (page === 'kabinet') cabinet();
    if (page === 'urok') lesson();
    if (page === 'admin') admin();
  }

  // Cabinet ----------------------------------------------------------------
  var MOON = '#F2B92A';
  function pct(done, all) { return all ? Math.round(done * 100 / all) : 0; }

  function loadSchool(c, uid) {
    return Promise.all([
      c.from('profiles').select('*').eq('id', uid).maybeSingle(),
      c.from('courses').select('*').gte('position', 0).order('position'),
      c.from('enrollments').select('course_id').eq('user_id', uid),
      c.from('lessons').select('id,course_id,position,title,is_free,video_url,audio_url,body').order('position'),
      c.from('progress').select('lesson_id,done_at').eq('user_id', uid),
      c.from('bookings').select('*').eq('user_id', uid).order('created_at', { ascending: false }).limit(5),
    ]).then(function (r) {
      var mine = (r[2].data || []).map(function (e) { return e.course_id; });
      var done = {};
      (r[4].data || []).forEach(function (p) { done[p.lesson_id] = true; });
      // The starter lesson from the database setup is a placeholder, not real content.
      var lessons = (r[3].data || []).filter(function (l) { return !/^Вводный урок курса\. Замените/.test(l.body || ''); });
      var courses = (r[1].data || []).map(function (co) {
        var ls = lessons.filter(function (l) { return l.course_id === co.id; });
        var d = ls.filter(function (l) { return done[l.id]; }).length;
        var next = ls.filter(function (l) { return !done[l.id]; })[0] || ls[0];
        return { c: co, own: mine.indexOf(co.id) >= 0, lessons: ls, done: d, next: next };
      });
      return { profile: r[0].data || {}, courses: courses, done: done, progress: r[4].data || [], bookings: r[5].data || [] };
    });
  }

  function cabinet() {
    sb().then(function (c) {
      return c.auth.getSession().then(function (r) {
        var s = r.data.session;
        if (!s) { location.replace('/reyestratsiia?next=kabinet'); return; }
        return loadSchool(c, s.user.id).then(function (data) { renderCabinet(data, s); });
      });
    }).catch(function () {});
  }

  function streak(rows) {
    var days = {};
    rows.forEach(function (p) { if (p.done_at) days[new Date(p.done_at).toDateString()] = true; });
    var d = new Date(), n = 0;
    if (!days[d.toDateString()]) d.setDate(d.getDate() - 1);
    while (days[d.toDateString()]) { n++; d.setDate(d.getDate() - 1); }
    return n;
  }
  var SVG = function (k, sz) { return ico(k, sz || 20); };

  function renderCabinet(data, s) {
    var el = function (id) { return document.getElementById(id); };
    var name = (data.profile.name || '').trim().split(/\s+/)[0] || (s.user.email || '').split('@')[0];
    if (/^tg\d+$/.test(name)) name = 'красавица';
    el('kname').textContent = name;
    el('kava').textContent = (name[0] || 'А').toUpperCase();
    if (data.profile.is_admin) el('kadm').hidden = false;

    var own = data.courses.filter(function (x) { return x.own; });
    var doneAll = Object.keys(data.done).length, st = streak(data.progress || []);
    if (st > 0) { el('kstreak').hidden = false; el('kstreak').querySelector('b').textContent = st; }
    el('kstats').innerHTML = own.length
      ? '<span>🎓 <b>' + own.length + '</b> ' + plural(own.length, 'курс', 'курса', 'курсов') + '</span><span>✅ <b>' + doneAll + '</b> ' + plural(doneAll, 'урок пройден', 'урока пройдено', 'уроков пройдено') + '</span>'
      : '';

    var hero = el('kcont');
    hero.className = 'khero'; hero.removeAttribute('aria-busy');
    // A course that is only an invite to a closed Telegram group: shown as a card with a join button, not as progress.
    var groupLink = function (x) { if (x.lessons.length !== 1) return ''; var m = String(x.lessons[0].body || '').match(/https:\/\/t\.me\/\+[\w-]+/); return m ? m[0] : ''; };
    var cont = own.filter(function (x) { return !groupLink(x) && x.lessons.length && x.done < x.lessons.length; })[0] || own.filter(function (x) { return !groupLink(x) && x.lessons.length; })[0];
    var fairy = '';
    if (cont) {
      var total = cont.lessons.length, p = pct(cont.done, total), fin = cont.done >= total;
      var idx = cont.next ? cont.lessons.indexOf(cont.next) + 1 : total;
      var r = 66, c = 2 * Math.PI * r;
      hero.style.setProperty('--c', cont.c.color || '#6A3FD0');
      hero.innerHTML = '<div class="kh1"><span class="keb">' + (fin ? 'Курс пройден 🎉' : (cont.done ? 'Продолжить' : 'Начать') + ' · урок ' + idx + ' из ' + total) + '</span>' +
        '<h2 class="kht">' + esc(cont.c.title) + '</h2>' +
        (cont.next && !fin ? '<span class="khl">' + SVG(kindOf(cont.next), 18) + esc(cont.next.title) + '</span>' : '') +
        '<span class="kbar"><i style="width:' + p + '%"></i></span>' +
        '<span><a class="kgo" href="/urok?c=' + encodeURIComponent(cont.c.id) + (cont.next && !fin ? '&l=' + cont.next.id : '') + '"><i>' + SVG('play', 16) + '</i>' + (fin ? 'Пересмотреть' : cont.done ? 'Продолжить' : 'Начать курс') + '</a></span></div>' +
        '<div class="kring"><svg viewBox="0 0 150 150" aria-hidden="true"><circle cx="75" cy="75" r="' + r + '" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="12"/><circle cx="75" cy="75" r="' + r + '" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + (c * (1 - p / 100)).toFixed(1) + '"/></svg><b>' + p + '%<small>' + cont.done + ' из ' + total + '</small></b></div>';
    } else if (own.length) {
      hero.style.setProperty('--c', own[0].c.color || '#6A3FD0');
      hero.innerHTML = '<div class="kh1"><span class="keb">Доступ открыт ✓</span><h2 class="kht">' + esc(own[0].c.title) + '</h2>' +
        '<span class="khl">Уроки скоро появятся здесь, мы сообщим в Telegram</span></div>';
    } else {
      hero.innerHTML = '<div class="kh1"><span class="keb">Ваш путь начинается здесь</span><h2 class="kht">Выберите первый курс</h2>' +
        '<span class="khl">Купленные курсы появятся здесь сами</span>' +
        '<span><a class="kgo" href="/#branches"><i>' + SVG('right', 16) + '</i>Смотреть курсы</a><a class="kgo2" href="/podarunok" data-tg-gift>Медитация в подарок</a></span></div>';
    }

    var rest = own.filter(function (x) { return x !== cont; });
    if (rest.length) {
      el('kmine').hidden = false;
      el('kmine').querySelector('h2').textContent = cont ? 'Ещё мои курсы' : 'Мои курсы';
      el('kcourses').innerHTML = rest.map(function (x) {
        var p = pct(x.done, x.lessons.length), g = groupLink(x);
        if (g) return '<a class="kcard" style="--c:' + esc(x.c.color) + '" href="' + esc(g) + '" target="_blank" rel="noopener">' +
          '<span class="kcov"><b>Telegram</b><small>' + esc(x.c.subtitle || 'Закрытая группа') + '</small></span>' +
          '<span class="kbody"><strong>' + esc(x.c.title) + '</strong><span style="color:#229ED9;font-weight:700">Войти в группу</span></span></a>';
        return '<a class="kcard" style="--c:' + esc(x.c.color) + '" href="/urok?c=' + encodeURIComponent(x.c.id) + '">' +
          '<span class="kcov"><b>' + (x.lessons.length ? p + '%' : 'Скоро') + '</b><small>' + (x.lessons.length && x.done >= x.lessons.length ? '✓ пройден' : esc(x.c.subtitle || 'Курс')) + '</small></span>' +
          '<span class="kbody"><strong>' + esc(x.c.title) + '</strong><span>' + (x.lessons.length ? x.done + ' из ' + x.lessons.length + ' уроков' : 'Уроки скоро появятся') + '</span></span></a>';
      }).join('');
    }
    var more = data.courses.filter(function (x) { return !x.own; });
    if (more.length) {
      el('kmore').hidden = false;
      el('kshop').innerHTML = more.slice(0, 6).map(function (x) {
        return '<a class="kshop" style="--c:' + esc(x.c.color) + '" href="' + esc(x.c.page || '/') + '"><i>' + SVG('lock', 18) + '</i><b>' + esc(x.c.title) + '</b><span>' + esc(x.c.subtitle || '') + '</span></a>';
      }).join('');
    }

    var bk = el('bklist'), nb = data.bookings.filter(function (b) { return b.status !== 'canceled' && b.status !== 'done'; })[0];
    if (bk && nb) bk.textContent = '📅 ' + nb.day_label + ', ' + nb.time_label + ' · ' + ({ new: 'ждёт подтверждения', confirmed: 'подтверждено' }[nb.status] || nb.status);

    var gift = TT.giftUrl();
    if (gift) document.querySelectorAll('[data-tg-gift]').forEach(function (a) { a.href = gift; a.target = '_blank'; a.rel = 'noopener'; });
    renderProfile(data, s);
  }

  // Gentle offer to link Telegram: one card at the bottom, at most once in three days.
  function tgOffer(s) {
    var key = 'tt_tg_offer', last = 0;
    try { last = Number(localStorage.getItem(key)) || 0; } catch (e) {}
    if (Date.now() - last < 3 * 864e5 || document.getElementById('tgoffer')) return;
    var el = document.createElement('div');
    el.id = 'tgoffer'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Привязать Telegram');
    el.style.cssText = 'position:fixed;left:12px;right:12px;bottom:16px;z-index:60;max-width:440px;margin:0 auto;background:#FFFFFF;border-radius:22px;box-shadow:0 12px 40px rgba(42,22,38,.18);padding:16px;display:flex;gap:12px;align-items:flex-start;transform:translateY(140%);transition:transform .45s cubic-bezier(.2,.8,.2,1)';
    el.innerHTML = '<span style="flex-shrink:0;width:44px;height:44px;border-radius:14px;background:#EEF6FC;color:#229ED9;display:grid;place-items:center">' + SVG('tg') + '</span>' +
      '<span style="flex:1;min-width:0"><b style="display:block;font-size:15px">Входите в кабинет в один клик</b>' +
      '<span style="display:block;font-size:14px;color:#5A4756;margin-top:2px">Привяжите Telegram и заходите без писем на почту.</span>' +
      '<span style="display:flex;gap:8px;margin-top:12px"><button type="button" id="tgoyes" style="font:inherit;font-size:14px;font-weight:700;border:none;border-radius:999px;padding:10px 16px;background:#229ED9;color:#FFFFFF;cursor:pointer;min-height:40px">Привязать Telegram</button>' +
      '<button type="button" id="tgono" style="font:inherit;font-size:14px;font-weight:600;border:none;border-radius:999px;padding:10px 14px;background:transparent;color:#6E5A69;cursor:pointer;min-height:40px">Позже</button></span>' +
      '<span id="tgomsg" style="display:block;font-size:13px;color:#5A4756;margin-top:6px"></span></span>';
    var hide = function () { try { localStorage.setItem(key, String(Date.now())); } catch (e) {} el.style.transform = 'translateY(140%)'; setTimeout(function () { el.remove(); }, 500); };
    setTimeout(function () {
      document.body.appendChild(el);
      requestAnimationFrame(function () { requestAnimationFrame(function () { el.style.transform = 'translateY(0)'; }); });
      el.querySelector('#tgono').addEventListener('click', hide);
      var yes = el.querySelector('#tgoyes');
      yes.addEventListener('click', function () {
        var w = window.open('', '_blank'); yes.disabled = true;
        api('/api/link/tg', {}, s.access_token).then(function (r) {
          if (w) w.location.href = r.url; else location.href = r.url;
          el.querySelector('#tgomsg').textContent = 'Нажмите «Старт» в боте и вернитесь сюда.';
          try { localStorage.setItem(key, String(Date.now())); } catch (e) {}
        }).catch(function (x) { if (w) w.close(); yes.disabled = false; el.querySelector('#tgomsg').textContent = x.message; });
      });
    }, 2500);
  }

  function renderProfile(data, s) {
    var sec = document.getElementById('profile'), box = document.getElementById('kprof');
    if (!sec || !box) return;
    sec.hidden = false;
    var p = data.profile || {};
    var mail = (s.user.email || '').indexOf('users.noreply') < 0 ? s.user.email : '';
    var linked = new URLSearchParams(location.search).get('linked');
    var note = { email: ['Почта привязана ✓', '#E6F4EA', '#2F7A4B'], expired: ['Ссылка устарела, отправьте ещё раз', '#FFF1E2', '#B35A00'], error: ['Не получилось, напишите нам в Telegram', '#FDE7E9', '#B3261E'] }[linked];
    box.innerHTML = (note ? '<div class="knote" role="status" style="background:' + note[1] + ';color:' + note[2] + '">' + note[0] + '</div>' : '') +
      '<div class="krow"><i>' + SVG('tg') + '</i><span class="kname"><b>Telegram</b><small>' + (p.telegram_id ? (p.telegram_username ? '@' + esc(p.telegram_username) : 'привязан') : 'вход в один клик') + '</small></span>' +
      (p.telegram_id ? '<span class="kok">✓</span>' : '<button type="button" class="kbtn" id="ktg">Привязать</button><span class="kmsg" id="ktgmsg"></span>') + '</div>' +
      '<div class="krow"><i>' + SVG('doc') + '</i><span class="kname"><b>Почта</b><small>' + (mail ? esc(mail) : 'чтобы видеть курсы, купленные с почты') + '</small></span>' +
      (mail ? '<span class="kok">✓</span>' : '<button type="button" class="kbtn" id="kmailbtn">Привязать</button><form class="kform" id="kmail" novalidate hidden><input type="email" name="email" placeholder="ваша@почта" autocomplete="email" required><button class="kbtn" type="submit">Отправить</button></form><span class="kmsg" id="kmailmsg"></span>') + '</div>' +
      '<div class="krow"><i>' + SVG('out') + '</i><span class="kname"><b>Другой браузер</b><small>открыть кабинет на компьютере</small></span><button type="button" class="kbtn l" id="kdev">Ссылка</button>' +
      '<span id="kdevbox" hidden class="kform"><input id="kdevurl" readonly aria-label="Ссылка для входа"><button type="button" class="kbtn" id="kdevcp">Скопировать</button></span><span class="kmsg" id="kdevmsg"></span></div>';
    if (linked) { var dw = sec.closest('details'); if (dw) dw.open = true; history.replaceState(null, '', location.pathname + '#profile'); setTimeout(function () { sec.scrollIntoView({ behavior: 'smooth' }); }, 300); }
    var mb = document.getElementById('kmailbtn');
    if (mb) mb.addEventListener('click', function () { mb.hidden = true; var f = document.getElementById('kmail'); f.hidden = false; f.email.focus(); });
    var dev = document.getElementById('kdev');
    if (dev) dev.addEventListener('click', function () {
      var m = document.getElementById('kdevmsg');
      dev.disabled = true; m.textContent = '';
      api('/api/link/device', {}, s.access_token).then(function (r) {
        dev.disabled = false; dev.hidden = true;
        document.getElementById('kdevbox').hidden = false;
        var inp = document.getElementById('kdevurl'); inp.value = r.url; inp.select();
        m.textContent = 'Срабатывает один раз, действует сутки';
      }).catch(function (x) { dev.disabled = false; m.textContent = x.message; });
    });
    var cp = document.getElementById('kdevcp');
    if (cp) cp.addEventListener('click', function () {
      var inp = document.getElementById('kdevurl'), m = document.getElementById('kdevmsg');
      var ok = function () { cp.textContent = 'Скопировано ✓'; m.textContent = 'Вставьте в адресную строку другого браузера'; };
      inp.select();
      if (navigator.clipboard) navigator.clipboard.writeText(inp.value).then(ok, function () { try { document.execCommand('copy'); ok(); } catch (e) {} });
      else { try { document.execCommand('copy'); ok(); } catch (e) {} }
    });
    var tgb = document.getElementById('ktg');
    if (tgb) tgb.addEventListener('click', function () {
      var m = document.getElementById('ktgmsg'), w = window.open('', '_blank');
      tgb.disabled = true;
      api('/api/link/tg', {}, s.access_token).then(function (r) {
        tgb.disabled = false;
        if (w) w.location.href = r.url; else location.href = r.url;
        m.textContent = 'Нажмите «Старт» в боте и обновите страницу';
      }).catch(function (x) { if (w) w.close(); tgb.disabled = false; m.textContent = x.message; });
    });
    if (!p.telegram_id) tgOffer(s);
    var mf = document.getElementById('kmail');
    if (mf) mf.addEventListener('submit', function (e) {
      e.preventDefault();
      var m = document.getElementById('kmailmsg'), b = mf.querySelector('button'), v = mf.email.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) { m.textContent = 'Похоже, в адресе ошибка'; return; }
      b.disabled = true; m.textContent = '';
      api('/api/link/email', { email: v }, s.access_token).then(function () {
        m.textContent = 'Письмо отправлено, нажмите в нём «Подтвердить»';
      }).catch(function (x) { b.disabled = false; m.textContent = x.message; });
    });
  }

  // Lesson page ------------------------------------------------------------
  var IC = {
    play: '<path d="M8 5.5v13l11-6.5z" fill="currentColor" stroke="none"/>',
    pause: '<rect x="6.5" y="5" width="4" height="14" rx="1.2" fill="currentColor" stroke="none"/><rect x="13.5" y="5" width="4" height="14" rx="1.2" fill="currentColor" stroke="none"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    left: '<path d="M15 5l-7 7 7 7"/>',
    right: '<path d="M9 5l7 7-7 7"/>',
    list: '<path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4" cy="6" r="1" fill="currentColor"/><circle cx="4" cy="12" r="1" fill="currentColor"/><circle cx="4" cy="18" r="1" fill="currentColor"/>',
    close: '<path d="M6 6l12 12M18 6L6 18"/>',
    video: '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z" fill="currentColor"/>',
    audio: '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    doc: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    text: '<path d="M5 6h14M5 10h14M5 14h10M5 18h7"/>',
    link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    tg: '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    lock: '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    back15: '<path d="M4 12a8 8 0 1 0 2.3-5.6"/><path d="M4 4v4h4"/>',
    fwd15: '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v4h-4"/>',
    out: '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>',
  };
  function ico(k, s) { return '<svg width="' + (s || 20) + '" height="' + (s || 20) + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + IC[k] + '</svg>'; }

  function ytId(url) { var m = (url || '').match(/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)([\w-]{11})/); return m && m[1]; }
  function vimeoId(url) { var m = (url || '').match(/vimeo\.com\/(?:video\/)?(\d+)/); return m && m[1]; }
  function safeUrl(u) { return /^https?:\/\//i.test(u || '') ? u : ''; }

  // Splits the lesson text into readable blocks and pulls out links to files.
  function parseBody(body, title) {
    var mats = [], blocks = [];
    var lines = String(body || '').replace(/\r/g, '').split('\n');
    var kept = [];
    lines.forEach(function (ln) {
      var t = ln.trim();
      if (/^https?:\/\/\S+$/.test(t)) { mats.push(t); return; }
      kept.push(ln);
    });
    if (mats.length) for (var k = kept.length - 1; k >= 0; k--) { if (kept[k].trim()) { kept[k] = kept[k].replace(/:\s*$/, '.'); break; } }
    kept.join('\n').split(/\n{2,}/).forEach(function (chunk) {
      var ls = chunk.split('\n').filter(function (x) { return x.trim(); });
      if (!ls.length) return;
      if (ls.every(function (x) { return /^\s*[-•*]\s+/.test(x); })) { blocks.push({ ul: ls.map(function (x) { return x.replace(/^\s*[-•*]\s+/, ''); }) }); return; }
      if (ls.length === 1 && /^#{1,3}\s+/.test(ls[0])) { blocks.push({ h: ls[0].replace(/^#+\s+/, '') }); return; }
      blocks.push({ p: ls.join('\n') });
    });
    var items = mats.map(function (u, i) {
      var low = u.toLowerCase(), kind = 'link', name = 'Ссылка', note = 'Откроется в новой вкладке';
      if (/\.pdf(\?|#|$)/.test(low)) { kind = 'doc'; name = mats.length === 1 ? title : 'Материал ' + (i + 1); note = 'PDF · можно открыть и сохранить себе'; }
      else if (/\.(docx?|pptx?|xlsx?|zip)(\?|#|$)/.test(low) || /drive\.google|docs\.google|dropbox/.test(low)) { kind = 'doc'; name = mats.length === 1 ? title : 'Материал ' + (i + 1); note = 'Файл к уроку'; }
      else if (/t\.me\//.test(low)) { kind = 'tg'; name = 'Перейти в Telegram'; note = 'Чат или канал курса'; }
      else if (ytId(u) || vimeoId(u)) { kind = 'video'; name = 'Дополнительное видео'; }
      return { url: u, kind: kind, name: name, note: note };
    });
    return { blocks: blocks, mats: items };
  }

  function inline(s) {
    return esc(s)
      .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
      .replace(/(https?:\/\/[^\s<]+)/g, '<a href="$1" target="_blank" rel="noopener">$1</a>')
      .replace(/\n/g, '<br>');
  }

  function richText(blocks) {
    return blocks.map(function (b) {
      if (b.ul) return '<ul>' + b.ul.map(function (x) { return '<li>' + inline(x) + '</li>'; }).join('') + '</ul>';
      if (b.h) return '<h3>' + inline(b.h) + '</h3>';
      return '<p>' + inline(b.p) + '</p>';
    }).join('');
  }

  function kindOf(l) {
    if (l.video_url) return 'video';
    if (l.audio_url) return 'audio';
    if (/https?:\/\/\S+\.(pdf|docx?)/i.test(l.body || '')) return 'doc';
    return 'text';
  }
  var KIND = { video: 'Видео', audio: 'Аудио', doc: 'Материалы', text: 'Текст' };

  function fmtTime(t) { t = Math.max(0, Math.floor(t || 0)); var m = Math.floor(t / 60), s = t % 60; return m + ':' + (s < 10 ? '0' : '') + s; }

  function playerHtml(l, color) {
    var id = ytId(l.video_url), vm = vimeoId(l.video_url);
    if (id) {
      return '<div class="uplayer" data-yt="' + id + '"><img src="https://i.ytimg.com/vi/' + id + '/maxresdefault.jpg" alt="" loading="eager" onerror="this.onerror=null;this.src=\'https://i.ytimg.com/vi/' + id + '/hqdefault.jpg\'">' +
        '<button type="button" class="ustart" aria-label="Смотреть урок"><span class="uplay">' + ico('play', 34) + '</span><span class="uhint">Смотреть урок</span></button></div>';
    }
    if (vm) return '<div class="uplayer"><iframe src="https://player.vimeo.com/video/' + vm + '?dnt=1" title="Видео урока" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe></div>';
    var v = safeUrl(l.video_url);
    if (v) return '<div class="uplayer"><video src="' + esc(v) + '" controls playsinline preload="metadata"></video></div>';
    return '';
  }

  function audioHtml(l, color, big) {
    var a = safeUrl(l.audio_url);
    if (!a) return '';
    var bars = '';
    for (var i = 0; i < 48; i++) bars += '<i style="height:' + (18 + Math.round(Math.abs(Math.sin(i * 0.7) * 30 + Math.sin(i * 1.9) * 16))) + '%"></i>';
    return '<div class="uaudio' + (big ? ' big' : '') + '" style="--c:' + esc(color) + '">' +
      '<audio preload="metadata" src="' + esc(a) + '"></audio>' +
      '<div class="uatop"><span class="uaico">' + ico('audio', 22) + '</span><span><b>' + (big ? 'Аудио урока' : 'Аудио к уроку') + '</b><small>Лучше в наушниках</small></span></div>' +
      '<div class="uawave" aria-hidden="true">' + bars + '</div>' +
      '<input class="uaseek" type="range" min="0" max="1000" value="0" step="1" aria-label="Перемотка">' +
      '<div class="uactrl"><span class="uatime">0:00</span>' +
      '<span class="uabtns"><button type="button" data-a="back" aria-label="Назад на 15 секунд">' + ico('back15', 22) + '</button>' +
      '<button type="button" data-a="play" class="uapp" aria-label="Слушать">' + ico('play', 26) + '</button>' +
      '<button type="button" data-a="fwd" aria-label="Вперёд на 15 секунд">' + ico('fwd15', 22) + '</button></span>' +
      '<button type="button" data-a="rate" class="uarate" aria-label="Скорость">1×</button></div></div>';
  }

  function wireAudio(root) {
    root.querySelectorAll('.uaudio').forEach(function (w) {
      var au = w.querySelector('audio'), seek = w.querySelector('.uaseek'), tm = w.querySelector('.uatime'), pp = w.querySelector('.uapp');
      var bars = w.querySelectorAll('.uawave i'), rates = [1, 1.25, 1.5, 0.75], ri = 0;
      function paint() {
        var p = au.duration ? au.currentTime / au.duration : 0;
        seek.value = Math.round(p * 1000);
        seek.style.setProperty('--p', (p * 100) + '%');
        tm.textContent = fmtTime(au.currentTime) + ' / ' + (au.duration ? fmtTime(au.duration) : '…');
        var lit = Math.round(p * bars.length);
        bars.forEach(function (b, i) { b.classList.toggle('on', i < lit); });
      }
      au.addEventListener('loadedmetadata', paint);
      au.addEventListener('timeupdate', paint);
      au.addEventListener('play', function () { w.classList.add('playing'); pp.innerHTML = ico('pause', 26); pp.setAttribute('aria-label', 'Пауза'); });
      au.addEventListener('pause', function () { w.classList.remove('playing'); pp.innerHTML = ico('play', 26); pp.setAttribute('aria-label', 'Слушать'); });
      au.addEventListener('ended', function () { w.dispatchEvent(new CustomEvent('uended', { bubbles: true })); });
      seek.addEventListener('input', function () { if (au.duration) au.currentTime = au.duration * seek.value / 1000; });
      w.addEventListener('click', function (e) {
        var b = e.target.closest('button[data-a]'); if (!b) return;
        var a = b.getAttribute('data-a');
        if (a === 'play') { if (au.paused) au.play().catch(function () {}); else au.pause(); }
        if (a === 'back') au.currentTime = Math.max(0, au.currentTime - 15);
        if (a === 'fwd') au.currentTime = Math.min(au.duration || 0, au.currentTime + 15);
        if (a === 'rate') { ri = (ri + 1) % rates.length; au.playbackRate = rates[ri]; b.textContent = String(rates[ri]).replace('.', ',') + '×'; }
      });
    });
  }

  function matsHtml(mats, color, hero) {
    if (!mats.length) return '';
    return '<div class="umats' + (hero ? ' hero' : '') + '">' + (hero ? '' : '<h2 class="uh2">Материалы</h2>') + mats.map(function (m) {
      var u = safeUrl(m.url); if (!u) return '';
      return '<a class="umat" href="' + esc(u) + '" target="_blank" rel="noopener" style="--c:' + esc(color) + '">' +
        '<span class="umico">' + ico(m.kind === 'tg' ? 'tg' : m.kind === 'video' ? 'video' : m.kind === 'doc' ? 'doc' : 'link', hero ? 30 : 22) + '</span>' +
        '<span class="umtx"><b>' + esc(m.name) + '</b><small>' + esc(m.note) + '</small></span>' +
        '<span class="umgo">' + (hero ? 'Открыть ' : '') + ico('out', 18) + '</span></a>';
    }).join('') + '</div>';
  }

  function ring(p, color) {
    var r = 22, c = 2 * Math.PI * r;
    return '<svg class="uring" width="56" height="56" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="' + r + '" fill="none" stroke="rgba(42,22,38,.1)" stroke-width="5"/>' +
      '<circle cx="28" cy="28" r="' + r + '" fill="none" stroke="' + esc(color) + '" stroke-width="5" stroke-linecap="round" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + (c * (1 - p / 100)).toFixed(1) + '" transform="rotate(-90 28 28)" style="transition:stroke-dashoffset .6s ease"/>' +
      '<text x="28" y="32" text-anchor="middle" font-size="13" font-weight="700" fill="#2A1626" font-family="Manrope,sans-serif">' + p + '%</text></svg>';
  }

  function lesson() {
    var q = new URLSearchParams(location.search);
    var cid = q.get('c');
    var box = document.getElementById('ubox');
    var fairy = document.getElementById('ufairy');
    sb().then(function (c) {
      return c.auth.getSession().then(function (r) {
        var s = r.data.session;
        if (!s) { location.replace('/reyestratsiia?next=' + encodeURIComponent('urok' + location.search)); return; }
        if (!cid) { location.replace('/kabinet'); return; }
        return Promise.all([
          c.from('courses').select('*').eq('id', cid).maybeSingle(),
          c.from('lessons').select('*').eq('course_id', cid).order('position'),
          c.from('progress').select('lesson_id').eq('user_id', s.user.id),
          c.from('enrollments').select('course_id').eq('user_id', s.user.id).eq('course_id', cid),
          c.from('profiles').select('is_admin,email,telegram_id').eq('id', s.user.id).maybeSingle(),
        ]).then(function (r2) {
          var course = r2[0].data, ls = (r2[1].data || []).filter(function (l) { return !/^Вводный урок курса\. Замените/.test(l.body || ''); }), done = {};
          (r2[2].data || []).forEach(function (p) { done[p.lesson_id] = true; });
          var owns = (r2[3].data || []).length > 0 || Boolean(r2[4].data && r2[4].data.is_admin);
          if (!course) { box.innerHTML = '<div class="card2 ulock"><h1 class="utitle" style="font-size:26px">Курс не найден</h1><p>Возможно, ссылка устарела.</p><a class="ubtn" href="/kabinet">Вернуться в кабинет</a></div>'; return; }
          var color = course.color || '#6A3FD0';
          box.style.setProperty('--c', color);
          if (!ls.length) { renderLocked(course, r2[4].data); return; }
          start(c, s, course, ls, done, owns, color);
        });
      });
    }).catch(function () {
      box.innerHTML = '<div class="card2 ulock"><h1 class="utitle" style="font-size:26px">Не удалось открыть урок</h1><p>Проверьте интернет и обновите страницу.</p><a class="ubtn" href="/kabinet">В кабинет</a></div>';
    });

    function renderLocked(course, prof) {
      var tgOnly = prof && /users\.noreply/.test(prof.email || '');
      document.title = course.title + ' — Татьяна Тосенко';
      box.innerHTML = '<div class="ulock card2">' +
        '<span class="ueyebrow"><i style="background:' + esc(course.color) + '"></i>' + esc(course.subtitle || 'Курс') + '</span>' +
        '<h1 class="utitle">' + esc(course.title) + '</h1>' +
        '<p>Уроки этого курса пока закрыты для вашего аккаунта.</p>' +
        '<div class="ulockrow">' + ico('lock', 22) + '<span>' + (tgOnly ? 'Покупали курс с почты? Привяжите её в профиле, и уроки появятся здесь.' : 'Если вы уже оплатили курс, напишите нам в Telegram, откроем доступ.') + '</span></div>' +
        '<div class="ubtns">' + (tgOnly ? '<a class="ubtn" href="/kabinet#profile">Привязать почту</a>' : '') +
        '<a class="ubtn ' + (tgOnly ? 'ghost' : '') + '" href="' + esc(course.page || '/') + '">О курсе</a>' +
        '<a class="ubtn ghost" href="https://t.me/Tatyanatosenko" target="_blank" rel="noopener">Написать в Telegram</a></div></div>';
    }

    function start(c, s, course, ls, done, owns, color) {
      var cur = null;
      var key = 'tt_last_' + cid;
      var lid = q.get('l');
      if (!lid) { try { lid = localStorage.getItem(key); } catch (e) {} }
      function find(id) { return ls.filter(function (l) { return l.id === id; })[0]; }
      function firstOpen() { return ls.filter(function (l) { return !done[l.id]; })[0] || ls[0]; }
      function count() { return ls.filter(function (l) { return done[l.id]; }).length; }

      box.innerHTML = '<div class="ugrid"><div class="umain" id="umain"></div>' +
        '<aside class="uside" id="uside" aria-label="Уроки курса"></aside></div>' +
        '<div class="ushade" id="ushade" hidden></div>';
      var bar = document.getElementById('lessontop');
      if (bar) {
        bar.innerHTML = '<a class="uback" href="/kabinet">' + ico('left', 18) + '<span>Кабинет</span></a>' +
          '<div class="ucourse"><b>' + esc(course.title) + '</b><span class="uprog"><i id="uprog" style="background:' + esc(color) + '"></i></span></div>' +
          '<span class="upct" id="upct"></span>' +
          '<button type="button" class="ulistbtn" id="ulistbtn" aria-controls="uside" aria-expanded="false">' + ico('list', 20) + '<span>Уроки</span></button>';
      }
      document.getElementById('umain').addEventListener('uended', function () { var b = document.getElementById('udone'); if (b && !done[cur.id]) toggle(b); });
      var side = document.getElementById('uside'), shade = document.getElementById('ushade'), lb = document.getElementById('ulistbtn');
      function drawer(open) {
        side.classList.toggle('open', open); shade.hidden = !open;
        if (lb) lb.setAttribute('aria-expanded', open ? 'true' : 'false');
        document.documentElement.style.overflow = open ? 'hidden' : '';
      }
      if (lb) lb.addEventListener('click', function () { drawer(!side.classList.contains('open')); });
      shade.addEventListener('click', function () { drawer(false); });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') drawer(false);
        if (/INPUT|TEXTAREA|SELECT/.test((e.target.tagName || '')) || e.metaKey || e.ctrlKey || e.altKey) return;
        var i = ls.indexOf(cur);
        if (e.key === 'ArrowRight' && ls[i + 1]) show(ls[i + 1].id, true);
        if (e.key === 'ArrowLeft' && ls[i - 1]) show(ls[i - 1].id, true);
      });

      function head() {
        var n = count(), p = pct(n, ls.length);
        var pr = document.getElementById('uprog'); if (pr) pr.style.width = p + '%';
        var pc = document.getElementById('upct'); if (pc) pc.textContent = n + ' из ' + ls.length;
        side.innerHTML = '<div class="usidehead"><div><span class="ueyebrow"><i style="background:' + esc(color) + '"></i>' + esc(course.subtitle || 'Курс') + '</span>' +
          '<b>' + esc(course.title) + '</b><small>' + n + ' из ' + ls.length + ' пройдено</small></div>' + ring(p, color) +
          '<button type="button" class="uclose" aria-label="Закрыть список">' + ico('close', 20) + '</button></div>' +
          (owns ? '' : '<div class="utrial"><b>Пробный урок</b><a href="' + esc(course.page || '/') + '">Открыть весь курс →</a></div>') +
          '<ol class="ulist">' + ls.map(function (l, k) {
            var d = done[l.id], on = cur && l.id === cur.id;
            return '<li><a href="/urok?c=' + encodeURIComponent(cid) + '&l=' + l.id + '" data-l="' + l.id + '" class="uitem' + (on ? ' on' : '') + (d ? ' done' : '') + '"' + (on ? ' aria-current="page"' : '') + '>' +
              '<span class="unum">' + (d ? ico('check', 16) : (k + 1)) + '</span>' +
              '<span class="utx"><span>' + esc(l.title) + '</span><small>' + ico(kindOf(l), 14) + KIND[kindOf(l)] + (l.duration ? ' · ' + esc(l.duration) : '') + '</small></span></a></li>';
          }).join('') + '</ol>';
        side.querySelector('.uclose').addEventListener('click', function () { drawer(false); });
        side.querySelectorAll('[data-l]').forEach(function (a) {
          a.addEventListener('click', function (e) {
            if (e.metaKey || e.ctrlKey || e.shiftKey) return;
            e.preventDefault(); drawer(false); show(a.getAttribute('data-l'), true);
          });
        });
        var on = side.querySelector('.uitem.on'), ol = side.querySelector('.ulist');
        if (on && ol) { var t = on.offsetTop - ol.offsetTop; if (t < ol.scrollTop || t + on.offsetHeight > ol.scrollTop + ol.clientHeight) ol.scrollTop = Math.max(0, t - 80); }
      }

      function show(id, push, keep) {
        cur = find(id) || firstOpen();
        try { localStorage.setItem(key, cur.id); } catch (e) {}
        var url = '/urok?c=' + encodeURIComponent(cid) + '&l=' + cur.id;
        if (push) history.pushState({ l: cur.id }, '', url); else history.replaceState({ l: cur.id }, '', url);
        document.title = cur.title + ' — ' + course.title;
        var i = ls.indexOf(cur), prev = ls[i - 1], next = ls[i + 1];
        var pb = parseBody(cur.body, cur.title);
        var k = kindOf(cur);
        var media = playerHtml(cur, color);
        var audio = audioHtml(cur, color, !media);
        var heroMats = !media && !audio && pb.mats.length;
        var main = document.getElementById('umain');
        main.innerHTML =
          '<div class="uhead"><span class="ueyebrow"><i style="background:' + esc(color) + '"></i>' + (isBonus(cur) ? 'Бонус к курсу' : 'Урок ' + (ls.slice(0, i).filter(function (x) { return !isBonus(x); }).length + 1) + ' из ' + ls.filter(function (x) { return !isBonus(x); }).length) + '</span>' +
          '<h1 class="utitle">' + esc(cur.title) + '</h1>' +
          '<div class="uchips">' + (cur.duration ? '<span>' + ico('clock', 16) + esc(cur.duration) + '</span>' : '') +
          (done[cur.id] ? '<span class="ok">' + ico('check', 16) + 'Пройден</span>' : '') + '</div></div>' +
          media + audio + (heroMats ? matsHtml(pb.mats, color, true) : '') +
          (cur.summary ? '<p class="ulead">' + inline(cur.summary) + '</p>' : '') +
          (pb.blocks.length ? '<div class="utext">' + richText(pb.blocks) + '</div>' : '') +
          (heroMats ? '' : matsHtml(pb.mats, color, false)) +
          '<div class="udone"><button type="button" id="udone" class="ubtn' + (done[cur.id] ? ' isdone' : '') + '">' +
          (done[cur.id] ? ico('check', 20) + 'Урок пройден' : 'Отметить пройденным') + '</button>' +
          '</div>' +
          '<nav class="unav" aria-label="Соседние уроки">' +
          (prev ? '<a class="ucard prev" data-l="' + prev.id + '" href="/urok?c=' + encodeURIComponent(cid) + '&l=' + prev.id + '"><small>' + ico('left', 16) + 'Предыдущий</small><b>' + esc(prev.title) + '</b></a>' : '<span></span>') +
          (next ? '<a class="ucard next" data-l="' + next.id + '" href="/urok?c=' + encodeURIComponent(cid) + '&l=' + next.id + '"><small>Следующий' + ico('right', 16) + '</small><b>' + esc(next.title) + '</b></a>'
            : '<a class="ucard next" href="/kabinet"><small>Это последний урок' + ico('right', 16) + '</small><b>Вернуться в кабинет</b></a>') +
          '</nav>';
        wireAudio(main);
        var yt = main.querySelector('[data-yt]');
        if (yt) yt.querySelector('button').addEventListener('click', function () {
          yt.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + yt.getAttribute('data-yt') + '?autoplay=1&rel=0&modestbranding=1&playsinline=1" title="' + esc(cur.title) + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
        });
        main.querySelectorAll('.unav [data-l]').forEach(function (a) {
          a.addEventListener('click', function (e) {
            if (e.metaKey || e.ctrlKey || e.shiftKey) return;
            e.preventDefault(); show(a.getAttribute('data-l'), true);
          });
        });
        var btn = document.getElementById('udone');
        btn.addEventListener('click', function () { toggle(btn); });
        head();
        if (!keep) window.scrollTo({ top: 0, behavior: push ? 'smooth' : 'auto' });
      }

      function toggle(btn) {
        var id = cur.id, was = done[id];
        btn.disabled = true;
        var qy = was ? c.from('progress').delete().eq('user_id', s.user.id).eq('lesson_id', id) : c.from('progress').upsert({ user_id: s.user.id, lesson_id: id });
        qy.then(function (res) {
          btn.disabled = false;
          if (res.error) { btn.textContent = 'Не сохранилось, попробуйте ещё раз'; return; }
          if (was) delete done[id]; else done[id] = true;
          mark();
          if (!was && count() === ls.length) { finished(); return; }
          if (!was) {
            var nx = document.querySelector('.ucard.next');
            if (nx) { nx.classList.add('pulse'); nx.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
          }
        });
      }

      // Updates only the button, the label and the progress, so a playing video keeps playing.
      function mark() {
        var d = done[cur.id], b = document.getElementById('udone');
        if (b) { b.className = 'ubtn' + (d ? ' isdone' : ''); b.innerHTML = d ? ico('check', 20) + 'Урок пройден' : 'Отметить пройденным'; }
        var n = document.querySelector('.udnote'); if (n) n.textContent = d ? 'Нажмите ещё раз, чтобы снять отметку' : 'Прогресс сохранится в кабинете';
        var ch = document.querySelector('.uchips'), ok = ch && ch.querySelector('.ok');
        if (ch && d && !ok) ch.insertAdjacentHTML('beforeend', '<span class="ok">' + ico('check', 16) + 'Пройден</span>');
        if (ok && !d) ok.remove();
        head();
      }

      function finished() {
        var main = document.getElementById('umain');
        var el = document.createElement('div');
        el.className = 'ufinish';
        el.setAttribute('role', 'status');
        el.innerHTML = '<span class="bob">' + (fairy ? fairy.innerHTML : '') + '</span><div><b>Курс пройден!</b><p>Вы прошли все ' + ls.length + ' ' + plural(ls.length, 'урок', 'урока', 'уроков') + ' курса «' + esc(course.title) + '». Татьяна будет рада вашему отзыву.</p>' +
          '<div class="ubtns"><a class="ubtn" href="https://t.me/Tatyanatosenko" target="_blank" rel="noopener">Поделиться отзывом</a><a class="ubtn ghost" href="/kabinet">В кабинет</a></div></div>';
        main.insertBefore(el, main.querySelector('.udone'));
        el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }

      window.addEventListener('popstate', function () { var l = new URLSearchParams(location.search).get('l'); if (l) show(l, false); });
      show(find(lid) ? lid : firstOpen().id, false);
    }
  }
  function plural(n, a, b, c) { var m = n % 10, h = n % 100; return m === 1 && h !== 11 ? a : m >= 2 && m <= 4 && (h < 12 || h > 14) ? b : c; }

  // Admin ------------------------------------------------------------------
  function when(t) {
    try { return new Date(t).toLocaleString('ru-RU', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }); } catch (e) { return t; }
  }

  function table(rows, cols) {
    if (!rows.length) return '<p style="color:#5A4756">Пока пусто.</p>';
    return '<div style="overflow-x:auto"><table class="atbl"><thead><tr>' + cols.map(function (c) { return '<th>' + c[0] + '</th>'; }).join('') + '</tr></thead><tbody>' +
      rows.map(function (r) { return '<tr>' + cols.map(function (c) { return '<td data-l="' + c[0] + '"><span>' + c[1](r) + '</span></td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table></div>';
  }

  function admin() {
    var box = document.getElementById('abox');
    sb().then(function (c) {
      return c.auth.getSession().then(function (r) {
        var s = r.data.session;
        if (!s) { location.replace('/reyestratsiia?next=admin'); return; }
        return c.from('profiles').select('is_admin').eq('id', s.user.id).maybeSingle().then(function (p) {
          if (!p.data || !p.data.is_admin) { box.innerHTML = '<p>У этого аккаунта нет доступа к админке.</p>'; return; }
          var out = document.getElementById('aout');
          if (out) out.addEventListener('click', function () { TT.signOut(); });
          var tabs = document.querySelectorAll('[data-atab]');
          function show(name) {
            tabs.forEach(function (t) { t.setAttribute('aria-current', t.getAttribute('data-atab') === name ? 'page' : 'false'); });
            box.innerHTML = '<p style="color:#6E5A69">Загружаем…</p>';
            ({ stats: stats, leads: leads, bookings: bookings, orders: orders, students: students, lessons: lessonsAdmin })[name](c, s, box);
          }
          tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.getAttribute('data-atab')); }); });
          show('stats');
        });
      });
    }).catch(function (e) { box.textContent = e.message; });
  }

  var SRC = { tiktok: 'TikTok', instagram: 'Instagram', facebook: 'Facebook', telegram: 'Telegram', youtube: 'YouTube', google: 'Google', bot: 'Бот', site: 'Сайт', direct: 'Напрямую', other: 'Другие сайты' };
  function srcName(x) { return SRC[x] || x || 'Напрямую'; }

  // The database returns at most 1000 rows per request: read page after page.
  function all(q) {
    var rows = [];
    function next(from) {
      return q(from, from + 999).then(function (r) {
        if (r.error) throw r.error;
        rows = rows.concat(r.data || []);
        return (r.data || []).length === 1000 && rows.length < 200000 ? next(from + 1000) : { data: rows };
      });
    }
    return next(0);
  }

  function stats(c, s, box, per) {
    per = per || 'week';
    var now = new Date(), d0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    var start, prev, title;
    if (per === 'day') { start = d0; prev = new Date(d0.getTime() - 864e5); title = 'Сегодня'; }
    else if (per === 'week') { start = new Date(d0.getTime() - ((d0.getDay() + 6) % 7) * 864e5); prev = new Date(start.getTime() - 7 * 864e5); title = 'С понедельника, ' + start.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long' }); }
    else if (per === 'month') { start = new Date(now.getFullYear(), now.getMonth(), 1); prev = new Date(now.getFullYear(), now.getMonth() - 1, 1); title = 'С 1 ' + start.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long' }).replace(/^1 /, ''); }
    else { start = new Date('2000-01-01'); prev = null; title = 'За всё время'; }
    var prevEnd = prev ? new Date(prev.getTime() + (now - start)) : null;
    var since = (prev || start).toISOString();
    Promise.all([
      all(function (a, b) { return c.from('visits').select('source,created_at').gte('created_at', since).order('created_at').range(a, b); }),
      all(function (a, b) { return c.from('leads').select('source,created_at').neq('kind', 'login').gte('created_at', since).order('created_at').range(a, b); }),
      all(function (a, b) { return c.from('bookings').select('source,created_at').gte('created_at', since).order('created_at').range(a, b); }),
      all(function (a, b) { return c.from('orders').select('source,amount,currency,created_at').eq('status', 'paid').neq('product_id', 'test1').gte('created_at', since).order('created_at').range(a, b); }),
    ]).then(function (r) {
      var rows = {}, tot = { v: 0, l: 0, b: 0, o: 0, m: {} }, old = { v: 0, l: 0, b: 0, o: 0 }, daysV = {}, daysL = {};
      function row(k) { k = String(k || 'direct').toLowerCase(); k = { site: 'direct', ig: 'instagram', fb: 'facebook', tt: 'tiktok', tg: 'telegram' }[k] || k; return rows[k] = rows[k] || { v: 0, l: 0, b: 0, o: 0, m: {} }; }
      function dk(t) { var x = new Date(t); return x.getFullYear() + '-' + x.getMonth() + '-' + x.getDate(); }
      function take(list, key, fn) {
        (list || []).forEach(function (x) {
          var t = new Date(x.created_at);
          if (t >= start) { tot[key]++; var o = row(x.source); o[key]++; fn && fn(o, x); if (key === 'v') daysV[dk(t)] = (daysV[dk(t)] || 0) + 1; if (key === 'l') daysL[dk(t)] = (daysL[dk(t)] || 0) + 1; }
          else if (prev && t >= prev && t < prevEnd) old[key]++;
        });
      }
      take(r[0].data, 'v'); take(r[1].data, 'l'); take(r[2].data, 'b');
      take(r[3].data, 'o', function (o, x) { [o.m, tot.m].forEach(function (m) { m[x.currency] = (m[x.currency] || 0) + Number(x.amount || 0); }); });
      function money(m) { var k = Object.keys(m); return k.length ? k.map(function (c) { return Math.round(m[c]).toLocaleString('ru-RU') + ' ' + c; }).join(' + ') : ''; }
      function diff(a, b) {
        if (!prev) return '';
        var word = { day: 'вчера', week: 'прошлой неделе', month: 'прошлому месяцу' }[per];
        var same = { day: 'как вчера', week: 'как на прошлой неделе', month: 'как в прошлом месяце' }[per];
        if (a === b) return same;
        return '<span style="color:' + (a > b ? '#2F8A57' : '#B23A48') + '">' + (a > b ? '+' : '−') + Math.abs(a - b) + '</span> ' + (per === 'day' ? 'ко вчера' : 'к ' + word);
      }
      function srcTable() {
        ['tiktok', 'instagram', 'telegram', 'direct'].forEach(function (k) { row(k); });
        var keys = Object.keys(rows).sort(function (a, b) { return (rows[b].v - rows[a].v) || (rows[b].l - rows[a].l); });
        var mx = Math.max.apply(null, keys.map(function (k) { return rows[k].v; }).concat([1]));
        var cell = function (n, strong) { return '<div style="text-align:center;font-variant-numeric:tabular-nums;' + (n ? 'color:#2A1626;font-weight:' + (strong ? 800 : 600) : 'color:#C9BEC5') + '">' + n + '</div>'; };
        var g = 'display:grid;grid-template-columns:minmax(0,1.7fr) repeat(4,minmax(0,1fr));gap:6px;align-items:center';
        return '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:6px 14px">' +
          '<div style="' + g + ';font-size:12px;color:#6E5A69;padding:10px 0 8px"><div>Откуда</div><div style="text-align:center">Зашли</div><div style="text-align:center">Подарок</div><div style="text-align:center">Записи</div><div style="text-align:center">Оплаты</div></div>' +
          keys.map(function (k) {
            var d = rows[k];
            return '<div style="' + g + ';padding:10px 0;border-top:1px solid rgba(42,22,38,.07);font-size:15px">' +
              '<div style="min-width:0"><div style="font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + esc(srcName(k)) + '</div>' +
              '<div style="height:4px;border-radius:4px;background:#F1EDEF;margin-top:6px"><div style="height:4px;border-radius:4px;background:#CDBDF3;width:' + Math.round(d.v * 100 / mx) + '%"></div></div></div>' +
              cell(d.v) + cell(d.l, true) + cell(d.b) + cell(d.o) + '</div>';
          }).join('') + '</div>' +
          (tot.m && Object.keys(tot.m).length ? '<p style="margin:8px 2px 0;font-size:13px;color:#6E5A69">Оплачено за период: ' + money(tot.m) + '</p>' : '');
      }
      var list = Object.keys(rows).map(function (k) { return { k: k, d: rows[k] }; }).sort(function (a, b) { return (b.d.v + b.d.l * 5) - (a.d.v + a.d.l * 5); });
      var tabs = [['day', 'Сегодня'], ['week', 'Неделя'], ['month', 'Месяц'], ['all', 'Всё время']].map(function (p) {
        var on = p[0] === per;
        return '<button type="button" data-per="' + p[0] + '" style="font:inherit;font-size:14px;font-weight:700;border:none;border-radius:999px;padding:8px 14px;cursor:pointer;min-height:36px;background:' + (on ? '#2A1626;color:#FFFFFF' : 'transparent;color:#6E5A69') + '">' + p[1] + '</button>';
      }).join('');
      var card = function (n, t, sub) { return '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:14px 16px"><div style="font-size:26px;font-weight:800">' + n + '</div><div style="color:#6E5A69;font-size:14px">' + t + '</div>' + (sub ? '<div style="font-size:13px;color:#6E5A69;margin-top:4px">' + sub + '</div>' : '') + '</div>'; };
      var chart = '';
      if (per === 'week' || per === 'month') {
        var n = per === 'week' ? 7 : new Date(now.getFullYear(), now.getMonth() + 1, 0).getDate(), bars = [], max = 1, i;
        for (i = 0; i < n; i++) { var dd = new Date(start.getTime() + i * 864e5 + 3600e3); max = Math.max(max, daysV[dk(dd)] || 0); }
        for (i = 0; i < n; i++) {
          var day = new Date(start.getTime() + i * 864e5 + 3600e3), v = daysV[dk(day)] || 0, l = daysL[dk(day)] || 0, future = day > now;
          var lab = per === 'week' ? ['пн', 'вт', 'ср', 'чт', 'пт', 'сб', 'вс'][i] : ((i + 1) % 5 === 0 || i === 0 ? String(i + 1) : '');
          bars.push('<div title="' + day.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long' }) + ': зашли ' + v + ', подарок ' + l + '" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;min-width:0">' +
            '<div style="font-size:11px;color:#6E5A69;height:14px">' + (per === 'week' && v ? v : '') + '</div>' +
            '<div style="width:100%;max-width:28px;height:90px;display:flex;align-items:flex-end"><div style="width:100%;border-radius:6px;background:' + (future ? 'rgba(42,22,38,.05)' : '#CDBDF3') + ';height:' + (future ? 6 : Math.max(4, Math.round(v * 86 / max))) + 'px"></div></div>' +
            '<div style="font-size:11px;color:#6E5A69;height:14px">' + lab + '</div></div>');
        }
        chart = '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:14px 16px;margin-bottom:20px"><div style="font-size:14px;color:#6E5A69;margin-bottom:8px">Заходы на сайт по дням</div><div style="display:flex;gap:' + (per === 'week' ? 8 : 3) + 'px;align-items:flex-end">' + bars.join('') + '</div></div>';
      }
      box.innerHTML = links() + '<div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:30px 0 6px"><strong>Статистика</strong>' +
        '<div style="display:inline-flex;background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:999px;padding:3px">' + tabs + '</div></div>' +
        '<p style="margin:0 0 14px;color:#6E5A69;font-size:14px">' + title + '</p>' +
        '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:12px">' +
        card(tot.v, 'Зашли на сайт', diff(tot.v, old.v)) + card(tot.l, 'Забрали подарок', diff(tot.l, old.l)) + card(tot.b, 'Записались на сессию', diff(tot.b, old.b)) + card(tot.o, 'Оплат', money(tot.m) || diff(tot.o, old.o)) + '</div>' +
        chart +
        '<strong style="display:block;margin-bottom:10px">Откуда пришли</strong>' +
        srcTable();
      box.querySelectorAll('[data-copy]').forEach(function (b) { b.addEventListener('click', function () { var v = b.getAttribute('data-copy'); (navigator.clipboard ? navigator.clipboard.writeText(v) : Promise.reject()).then(function () { b.textContent = 'Скопировано'; setTimeout(function () { b.textContent = 'Копировать'; }, 2000); }).catch(function () { prompt('Скопируйте ссылку', v); }); }); });
      box.querySelectorAll('[data-per]').forEach(function (b) { b.addEventListener('click', function () { box.style.opacity = '.5'; stats(c, s, box, b.getAttribute('data-per')); }); });
      box.style.opacity = '';
    }).catch(function (e) { box.textContent = e.message; box.style.opacity = ''; });
  }

  function links() {
    var o = location.origin;
    var row = function (name, url, where) {
      return '<div style="display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid rgba(42,22,38,.08)">' +
        '<div style="flex:1;min-width:0"><div style="font-weight:700">' + name + '</div>' +
        '<div style="color:#6E5A69;font-size:13px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + where + '</div></div>' +
        '<button type="button" data-copy="' + url + '" style="font:inherit;font-size:14px;font-weight:700;border:1px solid rgba(42,22,38,.16);border-radius:999px;padding:8px 14px;background:#FFFFFF;color:#2A1626;cursor:pointer;min-height:40px">Копировать</button></div>';
    };
    return '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:14px 16px 4px;max-width:560px">' +
      '<strong style="display:block">Ссылка в профиль соцсети</strong>' +
      '<p style="margin:4px 0 10px;color:#6E5A69;font-size:14px">Так в статистике будет видно, кто пришел из TikTok, а кто из Instagram.</p>' +
      row('TikTok', o + '/?utm_source=tiktok', 'Изменить профиль, поле «Веб-сайт»') +
      row('Instagram', o + '/?utm_source=instagram', 'Редактировать профиль, «Ссылки»') +
      '</div>';
  }

  function leads(c, s, box) {
    c.from('leads').select('*').neq('kind', 'login').order('created_at', { ascending: false }).limit(300).then(function (r) {
      var rows = r.data || [];
      var csv = 'data:text/csv;charset=utf-8,' + encodeURIComponent('date,name,email,telegram,source\n' + rows.map(function (x) {
        return [x.created_at, x.name, x.email, x.telegram_username, x.source].map(function (v) { return '"' + String(v || '').replace(/"/g, '""') + '"'; }).join(',');
      }).join('\n'));
      var cols = [['Когда', function (x) { return when(x.created_at); }], ['Имя', function (x) { return esc(x.name); }],
          ['Контакт', function (x) { return x.telegram_username ? '<a href="https://t.me/' + esc(x.telegram_username) + '" target="_blank">@' + esc(x.telegram_username) + '</a>' : esc(x.email || x.telegram_id || ''); }],
          ['Откуда', function (x) { return esc(srcName(x.source)); }]];
      box.innerHTML = '<div class="ahead"><strong>Забрали подарок: ' + rows.length + '</strong><input class="ainp" id="lq" type="search" placeholder="Поиск по имени или контакту"><a href="' + csv + '" download="podarok.csv" style="font-weight:700;color:#6A3FD0">Скачать таблицу</a></div><div id="lt">' + table(rows, cols) + '</div>';
      document.getElementById('lq').addEventListener('input', function () {
        var q = this.value.trim().toLowerCase();
        document.getElementById('lt').innerHTML = table(rows.filter(function (x) { return !q || [x.name, x.email, x.telegram_username, srcName(x.source)].join(' ').toLowerCase().indexOf(q) > -1; }), cols);
      });
    });
  }

  function bookings(c, s, box) {
    c.from('bookings').select('*').order('created_at', { ascending: false }).limit(200).then(function (r) {
      var rows = r.data || [];
      var opts = [['new', 'Новая', '#6A3FD0', '#F1ECFD'], ['confirmed', 'Подтверждена', '#2F7A4B', '#E8F5EC'], ['done', 'Проведена', '#5A4756', '#F1EDEF'], ['canceled', 'Отменена', '#B23A48', '#FCEBED']];
      function st(v) { return opts.filter(function (o) { return o[0] === v; })[0] || opts[0]; }
      function link(ct) {
        ct = String(ct || '').trim();
        if (/^@?[A-Za-z][A-Za-z0-9_]{3,}$/.test(ct)) return 'https://t.me/' + ct.replace('@', '');
        if (/^\+?[\d\s()-]{7,}$/.test(ct)) return 'tel:' + ct.replace(/[^\d+]/g, '');
        if (/@.+\./.test(ct)) return 'mailto:' + ct;
        return '';
      }
      var fresh = rows.filter(function (x) { return !x.status || x.status === 'new'; }).length;
      box.innerHTML = '<div style="display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin-bottom:14px"><strong style="font-size:18px">Записи на сессии</strong><span style="color:#6E5A69;font-size:14px">' + (fresh ? 'Новых: ' + fresh : 'Новых нет') + '</span></div>' +
        (rows.length ? '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px">' + rows.map(function (x) {
          var o = st(x.status), href = link(x.contact);
          return '<article style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:20px;padding:16px;display:flex;flex-direction:column;gap:12px' + (x.status === 'canceled' ? ';opacity:.6' : '') + '">' +
            '<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px"><div><div style="font-size:18px;font-weight:800;line-height:1.2">' + esc(x.day_label) + '</div><div style="color:#6E5A69;font-size:14px;margin-top:2px">' + esc(x.time_label) + ' по Киеву</div></div>' +
            '<select data-bk="' + x.id + '" aria-label="Статус" style="font:inherit;font-size:13px;font-weight:700;border:none;border-radius:999px;padding:7px 12px;background:' + o[3] + ';color:' + o[2] + ';cursor:pointer;-webkit-appearance:none;appearance:none">' +
            opts.map(function (p) { return '<option value="' + p[0] + '"' + (p[0] === o[0] ? ' selected' : '') + '>' + p[1] + '</option>'; }).join('') + '</select></div>' +
            '<div style="display:flex;justify-content:space-between;gap:10px;padding:10px 12px;background:#F7F3F1;border-radius:12px;font-size:15px"><span>' + esc(x.service) + '</span><b style="white-space:nowrap">' + esc(x.price) + '</b></div>' +
            '<div><div style="font-weight:700">' + esc(x.name) + '</div><div style="font-size:14px;color:#6E5A69;margin-top:2px">' + esc(x.contact) + '</div></div>' +
            (x.note ? '<div style="font-size:14px;color:#5A4756;border-left:3px solid #CDBDF3;padding:2px 0 2px 10px">' + esc(x.note) + '</div>' : '') +
            (href ? '<a href="' + href + '" target="_blank" rel="noopener" style="align-self:flex-start;font-weight:700;font-size:14px;color:#FFFFFF;background:#2A1626;border-radius:999px;padding:9px 16px;text-decoration:none">' + (href.indexOf('t.me') > 0 ? 'Написать в Telegram' : href.indexOf('tel:') === 0 ? 'Позвонить' : 'Написать на почту') + '</a>' : '') +
            '<div style="font-size:12px;color:#9A8A96">Записались ' + when(x.created_at) + '</div></article>';
        }).join('') + '</div>' : '<p style="color:#6E5A69">Записей пока нет.</p>');
      box.querySelectorAll('[data-bk]').forEach(function (sel) {
        sel.addEventListener('change', function () {
          var o = st(sel.value); sel.style.background = o[3]; sel.style.color = o[2];
          sel.closest('article').style.opacity = sel.value === 'canceled' ? '.6' : '';
          c.from('bookings').update({ status: sel.value }).eq('id', sel.getAttribute('data-bk')).then(function () {});
        });
      });
    });
  }

  function orders(c, s, box) {
    c.from('orders').select('*').order('created_at', { ascending: false }).limit(200).then(function (r) {
      var rows = r.data || [];
      var NAMES = { dar: 'Раскрытие дара', kvant: 'Сборник медитаций', epoha: 'Женщина новой эпохи', dostatok: 'Магия достатка', tayemnytsia: 'Тайна счастливой женщины', kundalini: 'Пространство Кундалини', test1: 'Тестовая оплата' };
      var ST = { paid: ['Оплачено', '#2F7A4B', '#E8F5EC'], pending: ['Ждет оплаты', '#9A6A00', '#FFF4D6'], created: ['Ждет оплаты', '#9A6A00', '#FFF4D6'], expired: ['Не оплатили', '#6E5A69', '#F1EDEF'], declined: ['Отклонено', '#B23A48', '#FCEBED'], refunded: ['Возврат', '#B23A48', '#FCEBED'] };
      function st(v) { return ST[v] || [v || 'Без статуса', '#6E5A69', '#F1EDEF']; }
      var paid = rows.filter(function (x) { return x.status === 'paid'; }), sum = {};
      paid.forEach(function (x) { sum[x.currency] = (sum[x.currency] || 0) + Number(x.amount); });
      var cur = function (k) { return k === 'UAH' ? '₴' : k === 'USD' ? '$' : k; };
      var total = Object.keys(sum).map(function (k) { return Math.round(sum[k]).toLocaleString('ru-RU') + ' ' + cur(k); }).join(' + ') || '0 ₴';
      var tryN = rows.length - paid.length;
      var card = function (n, t) { return '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:12px"><div style="font-size:20px;font-weight:800;white-space:nowrap">' + n + '</div><div style="color:#6E5A69;font-size:14px">' + t + '</div></div>'; };
      box.innerHTML = '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-bottom:18px">' + card(total, 'Оплачено') + card(paid.length, 'Покупок') + card(tryN, 'Не оплатили') + '</div>' +
        (rows.length ? '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:4px 16px">' + rows.map(function (x, i) {
          var o = st(x.status);
          return '<div style="display:flex;justify-content:space-between;gap:12px;padding:14px 0;' + (i ? 'border-top:1px solid rgba(42,22,38,.07)' : '') + '">' +
            '<div style="min-width:0"><div style="font-weight:700">' + esc(NAMES[x.product_id] || x.product_id) + '</div>' +
            '<div style="font-size:14px;color:#5A4756;margin-top:2px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(x.name || '') + (x.email ? ', ' + esc(x.email) : '') + '</div>' +
            '<div style="font-size:12px;color:#9A8A96;margin-top:4px">' + when(x.created_at) + '</div></div>' +
            '<div style="text-align:right;flex-shrink:0"><div style="font-weight:800;white-space:nowrap">' + Math.round(Number(x.amount)).toLocaleString('ru-RU') + ' ' + cur(x.currency) + '</div>' +
            '<span style="display:inline-block;margin-top:6px;font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px;background:' + o[2] + ';color:' + o[1] + '">' + o[0] + '</span>' +
            (x.status === 'paid' ? '<br><button type="button" data-ll="' + esc(x.id) + '" style="margin-top:8px;font:inherit;font-size:12px;font-weight:700;border:1px solid rgba(42,22,38,.16);border-radius:999px;padding:6px 10px;background:#FFFFFF;color:#2A1626;cursor:pointer">Ссылка для входа</button>' : '') +
            '</div></div>';
        }).join('') + '</div>' : '<p style="color:#6E5A69">Оплат пока нет.</p>');
      box.querySelectorAll('[data-ll]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          btn.disabled = true; btn.textContent = 'Создаем…';
          api('/api/admin/loginlink', { order: btn.getAttribute('data-ll') }, s.access_token).then(function (r) {
            var done = function () { btn.textContent = 'Скопировано, ссылка постоянная'; };
            (navigator.clipboard ? navigator.clipboard.writeText(r.link) : Promise.reject()).then(done).catch(function () { prompt('Ссылка для входа (постоянная, только для этой ученицы)', r.link); done(); });
          }).catch(function (e) { btn.disabled = false; btn.textContent = e.message || 'Ошибка'; });
        });
      });
    });
  }

  function students(c, s, box) {
    Promise.all([
      c.from('enrollments').select('course_id,created_at,source,user_id').order('created_at', { ascending: false }).limit(300),
      c.from('profiles').select('id,name,email,telegram_username,telegram_id'),
      c.from('courses').select('id,title').order('position'),
    ]).then(function (r) {
      var people = {};
      (r[1].data || []).forEach(function (p) { people[p.id] = p; });
      var courses = r[2].data || [];
      var title = {}; courses.forEach(function (co) { title[co.id] = co.title; });
      box.innerHTML = '<form id="grant" class="card2" style="padding:18px;display:grid;gap:10px;margin-bottom:18px"><strong>Открыть курс вручную</strong>' +
        '<input class="ainp" name="who" placeholder="Почта, @ник в Telegram или Telegram id" required autocomplete="off">' +
        '<select class="ainp" name="course">' + courses.map(function (co) { return '<option value="' + esc(co.id) + '">' + esc(co.title) + '</option>'; }).join('') + '</select>' +
        '<label style="display:flex;gap:8px;align-items:center;font-size:14px"><input type="checkbox" name="notify" checked>Сообщить ученице (в Telegram или на почту) со ссылкой для входа</label>' +
        '<button class="abtn" type="submit">Открыть доступ</button><span id="gmsg" style="font-weight:600"></span></form>' +
        '<details class="card2" style="padding:16px 18px;margin-bottom:18px"><summary style="cursor:pointer;font-weight:700">Объединить два аккаунта одной ученицы</summary>' +
        '<p style="margin:10px 0;color:#5A4756;font-size:14px">Если ученица заходила и через Telegram, и через почту, у неё два кабинета. Укажите оба, курсы и прогресс соберутся в одном.</p>' +
        '<form id="merge" style="display:grid;gap:10px"><input class="ainp" name="a" placeholder="Почта ученицы" required autocomplete="off"><input class="ainp" name="b" placeholder="@ник в Telegram или Telegram id" required autocomplete="off">' +
        '<button class="abtn" type="submit">Объединить</button><span id="mmsg" style="font-weight:600"></span></form></details>' +
        table(r[0].data || [], [['Ученица', function (x) { var p = people[x.user_id] || {}; var ct = [p.email && p.email.indexOf('users.noreply') < 0 ? p.email : '', p.telegram_username ? '@' + p.telegram_username : (p.telegram_id ? 'Telegram' : '')].filter(Boolean).join(' · '); return '<b>' + esc(p.name || '—') + '</b><br><small>' + esc(ct) + '</small>'; }],
          ['Курс', function (x) { return esc(title[x.course_id] || x.course_id); }], ['С', function (x) { return when(x.created_at); }]]);
      document.getElementById('grant').addEventListener('submit', function (e) {
        e.preventDefault();
        var f = e.target, msg = document.getElementById('gmsg');
        msg.textContent = 'Открываем…';
        api('/api/admin/grant', { who: f.who.value, course: f.course.value, notify: f.notify.checked }, s.access_token)
          .then(function (r) {
            students(c, s, box);
            setTimeout(function () { var m = document.getElementById('gmsg'); if (m) m.textContent = 'Готово: доступ открыт' + (r.name ? ' для ' + r.name : '') + (r.sent === 'telegram' ? ', сообщение ушло в Telegram.' : r.sent === 'email' ? ', письмо отправлено.' : '.'); }, 400);
          })
          .catch(function (x) { msg.textContent = x.message; });
      });
      document.getElementById('merge').addEventListener('submit', function (e) {
        e.preventDefault();
        var f = e.target, msg = document.getElementById('mmsg');
        if (!window.confirm('Объединить аккаунты? Второй аккаунт будет удалён, его курсы перейдут в первый.')) return;
        msg.textContent = 'Объединяем…';
        api('/api/admin/merge', { a: f.a.value, b: f.b.value }, s.access_token)
          .then(function (r) { msg.textContent = 'Готово, всё в одном кабинете' + (r.kept ? ' (' + r.kept + ')' : '') + '.'; setTimeout(function () { students(c, s, box); }, 1200); })
          .catch(function (x) { msg.textContent = x.message; });
      });
    });
  }

  function lessonsAdmin(c, s, box) {
    c.from('courses').select('id,title,color').order('position').then(function (r) {
      var courses = r.data || [];
      var saved = ''; try { saved = sessionStorage.getItem('tt_acourse') || ''; } catch (e) {}
      box.innerHTML = '<div class="ahead"><select id="acourse" class="ainp" style="max-width:420px">' + courses.map(function (co) { return '<option value="' + esc(co.id) + '"' + (co.id === saved ? ' selected' : '') + '>' + esc(co.title) + '</option>'; }).join('') + '</select>' +
        '<a id="aprev" class="alink" target="_blank" rel="noopener">Открыть как ученица ↗</a></div>' +
        '<p class="ahelp">Нажмите на урок, чтобы изменить. Видео: ссылка YouTube или Vimeo. Файлы (PDF) вставьте ссылкой отдельной строкой в текст, они станут красивой карточкой «Материалы».</p><div id="alist"></div>';
      var sel = document.getElementById('acourse');
      var hasExtra = true;
      function load(openId) {
        try { sessionStorage.setItem('tt_acourse', sel.value); } catch (e) {}
        document.getElementById('aprev').href = '/urok?c=' + encodeURIComponent(sel.value);
        c.from('lessons').select('*').eq('course_id', sel.value).order('position').then(function (lr) {
          var ls = lr.data || [];
          if (ls[0]) hasExtra = 'duration' in ls[0];
          var list = document.getElementById('alist');
          list.innerHTML = (ls.length ? '<ol class="alist">' + ls.map(function (l, i) { return row(l, i, ls.length); }).join('') + '</ol>' : '<p class="ahelp">В этом курсе пока нет уроков.</p>') +
            '<details class="card2 aedit anew"' + (ls.length ? '' : ' open') + '><summary><span class="aplus">+</span>Добавить урок</summary>' + form({ course_id: sel.value, position: ls.length ? Number(ls[ls.length - 1].position) + 1 : 1 }, true) + '</details>';
          list.querySelectorAll('form').forEach(function (f) { wire(f, ls); });
          list.querySelectorAll('[data-move]').forEach(function (b) {
            b.addEventListener('click', function (e) {
              e.preventDefault(); e.stopPropagation();
              var i = Number(b.getAttribute('data-i')), j = i + Number(b.getAttribute('data-move'));
              if (!ls[j]) return;
              var a = ls[i], z = ls[j], pa = a.position, pz = z.position;
              if (pa === pz) { pa = i; pz = j; }
              Promise.all([c.from('lessons').update({ position: pz }).eq('id', a.id), c.from('lessons').update({ position: pa }).eq('id', z.id)]).then(function () { load(); });
            });
          });
          if (openId) { var d = list.querySelector('[data-row="' + openId + '"]'); if (d) d.open = true; }
        });
      }
      function kind(l) { return l.video_url ? '🎬 Видео' : l.audio_url ? '🎧 Аудио' : /https?:\/\/\S+\.(pdf|docx?)/i.test(l.body || '') ? '📄 Материалы' : '📝 Текст'; }
      function row(l, i, n) {
        return '<li><details class="card2 aedit" data-row="' + l.id + '"><summary>' +
          '<span class="anum">' + (i + 1) + '</span><span class="aname"><b>' + esc(l.title) + '</b><small>' + kind(l) + (l.duration ? ' · ' + esc(l.duration) : '') + (l.is_free ? ' · <em>бесплатный</em>' : '') + '</small></span>' +
          '<span class="amove"><button type="button" data-move="-1" data-i="' + i + '" aria-label="Выше"' + (i ? '' : ' disabled') + '>↑</button><button type="button" data-move="1" data-i="' + i + '" aria-label="Ниже"' + (i < n - 1 ? '' : ' disabled') + '>↓</button></span></summary>' +
          form(l, false) + '</details></li>';
      }
      function form(l, isNew) {
        return '<form data-id="' + (l.id || '') + '" class="aform">' +
          '<label>Название<input class="ainp" name="title" required placeholder="Например: 1-й эфир. Начало" value="' + esc(l.title || '') + '"></label>' +
          (hasExtra ? '<label><span>Коротко о чём урок <small>(необязательно)</small></span><input class="ainp" name="summary" placeholder="Одна-две фразы под заголовком" value="' + esc(l.summary || '') + '"></label>' : '') +
          '<div class="a2"><label>Видео<input class="ainp" name="video" inputmode="url" placeholder="https://youtu.be/…" value="' + esc(l.video_url || '') + '"><small class="avid"></small></label>' +
          '<label><span>Аудио <small>(mp3, необязательно)</small></span><input class="ainp" name="audio" inputmode="url" placeholder="https://…/meditaciya.mp3" value="' + esc(l.audio_url || '') + '"></label></div>' +
          '<div class="a2">' + (hasExtra ? '<label><span>Длительность <small>(необязательно)</small></span><input class="ainp" name="duration" placeholder="1 ч 20 мин" value="' + esc(l.duration || '') + '"></label>' : '') +
          '<label>Порядок<input class="ainp" name="position" type="number" value="' + esc(l.position) + '"></label></div>' +
          '<label><span>Текст урока <small>Пустая строка = новый абзац, «- » в начале строки = список, **так** = жирный</small></span><textarea class="ainp" name="body" rows="6" placeholder="Задание, пояснения, ссылки на материалы">' + esc(l.body || '') + '</textarea></label>' +
          '<label class="acheck"><input type="checkbox" name="free"' + (l.is_free ? ' checked' : '') + '>Бесплатный урок: видят все, даже без покупки</label>' +
          '<div class="arow"><button class="abtn" type="submit">' + (isNew ? 'Добавить урок' : 'Сохранить') + '</button>' +
          (isNew ? '' : '<a class="alink" target="_blank" rel="noopener" href="/urok?c=' + encodeURIComponent(l.course_id) + '&l=' + l.id + '">Посмотреть ↗</a><button type="button" data-del class="adel">Удалить</button>') +
          '<span class="amsg"></span></div></form>';
      }
      function vidNote(f) {
        var v = f.video.value.trim(), n = f.querySelector('.avid');
        if (!n) return;
        n.textContent = !v ? '' : /(youtu\.be\/|youtube\.com)/.test(v) ? (/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)[\w-]{11}/.test(v) ? '✓ YouTube' : 'Похоже, ссылка YouTube неполная') : /vimeo\.com\/(video\/)?\d+/.test(v) ? '✓ Vimeo' : /^https?:\/\//.test(v) ? 'Видеофайл' : 'Ссылка должна начинаться с https://';
      }
      function wire(f, ls) {
        vidNote(f);
        f.video.addEventListener('input', function () { vidNote(f); });
        f.addEventListener('submit', function (e) {
          e.preventDefault();
          var m = f.querySelector('.amsg'), b = f.querySelector('button[type=submit]');
          var url = function (v) { v = v.trim(); return v ? v : null; };
          var row = { course_id: sel.value, position: Number(f.position.value) || 0, title: f.title.value.trim(), video_url: url(f.video.value), audio_url: url(f.audio.value), body: f.body.value.trim() || null, is_free: f.free.checked };
          if (f.summary) row.summary = f.summary.value.trim() || null;
          if (f.duration) row.duration = f.duration.value.trim() || null;
          if (!row.title) { m.textContent = 'Укажите название.'; return; }
          if ((row.video_url && !/^https?:\/\//.test(row.video_url)) || (row.audio_url && !/^https?:\/\//.test(row.audio_url))) { m.textContent = 'Ссылки должны начинаться с https://'; return; }
          b.disabled = true; m.style.color = '#6E5A69'; m.textContent = 'Сохраняем…';
          var id = f.getAttribute('data-id');
          var q = id ? c.from('lessons').update(row).eq('id', id).select('id') : c.from('lessons').insert(row).select('id');
          q.then(function (res) {
            b.disabled = false;
            if (res.error) { m.style.color = '#B3261E'; m.textContent = res.error.message; return; }
            load((res.data && res.data[0] && res.data[0].id) || id);
          });
        });
        var del = f.querySelector('[data-del]');
        if (del) del.addEventListener('click', function () {
          if (!window.confirm('Удалить урок «' + f.title.value + '»? Отметки учениц о нём тоже удалятся.')) return;
          c.from('lessons').delete().eq('id', f.getAttribute('data-id')).then(function () { load(); });
        });
      }
      sel.addEventListener('change', function () { load(); });
      load();
    });
  }
})();
