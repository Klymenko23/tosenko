/* Site logic: contacts, booking, login, payments, cabinet, lessons, admin.
   Without settings (window.TT_CONFIG) the pages keep working as a demo. */
(function () {
  var cfg = window.TT_CONFIG || {};
  var on = Boolean(cfg.supabaseUrl && cfg.supabaseKey);
  var sbPromise = null;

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
      return api('/api/pay', d).then(function (r) {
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
    tgLogin: function () {
      if (cfg.bot) location.href = 'https://t.me/' + cfg.bot + '?start=login';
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
      history.replaceState(null, '', location.pathname);
      return c.auth.verifyOtp({ token_hash: t, type: 'magiclink' });
    }).catch(function () {}) : Promise.resolve();
    ready.then(go);
  });

  function go() {
    var page = document.body.getAttribute('data-page');
    session().then(function (s) {
      if (!s) return;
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
      c.from('courses').select('*').order('position'),
      c.from('enrollments').select('course_id').eq('user_id', uid),
      c.from('lessons').select('id,course_id,position,title,is_free').order('position'),
      c.from('progress').select('lesson_id').eq('user_id', uid),
      c.from('bookings').select('*').eq('user_id', uid).order('created_at', { ascending: false }).limit(5),
    ]).then(function (r) {
      var mine = (r[2].data || []).map(function (e) { return e.course_id; });
      var done = {};
      (r[4].data || []).forEach(function (p) { done[p.lesson_id] = true; });
      var lessons = r[3].data || [];
      var courses = (r[1].data || []).map(function (co) {
        var ls = lessons.filter(function (l) { return l.course_id === co.id; });
        var d = ls.filter(function (l) { return done[l.id]; }).length;
        var next = ls.filter(function (l) { return !done[l.id]; })[0] || ls[0];
        return { c: co, own: mine.indexOf(co.id) >= 0, lessons: ls, done: d, next: next };
      });
      return { profile: r[0].data || {}, courses: courses, done: done, bookings: r[5].data || [] };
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

  function renderCabinet(data, s) {
    var name = (data.profile.name || '').trim() || (s.user.email || '').split('@')[0];
    if (/^tg\d+$/.test(name)) name = 'ученица';
    var el = function (id) { return document.getElementById(id); };
    if (el('kname')) el('kname').textContent = name;
    if (el('kava')) el('kava').textContent = (name[0] || 'А').toUpperCase();
    if (el('kdemo')) el('kdemo').remove();
    var head = document.querySelector('.apphead .w div');
    if (head && !el('kout')) {
      var out = document.createElement('button');
      out.id = 'kout'; out.type = 'button'; out.textContent = 'Выйти';
      out.style.cssText = 'font:inherit;font-weight:600;font-size:14px;border:1px solid rgba(42,22,38,.15);background:#FFFFFF;border-radius:999px;padding:8px 14px;cursor:pointer;color:#2A1626';
      out.addEventListener('click', TT.signOut);
      head.appendChild(out);
    }
    if (data.profile.is_admin && head && !el('kadm')) {
      var a = document.createElement('a');
      a.id = 'kadm'; a.href = '/admin'; a.textContent = 'Админка';
      a.style.cssText = 'font-weight:700;font-size:14px;color:#6A3FD0';
      head.insertBefore(a, head.firstChild);
    }

    var own = data.courses.filter(function (x) { return x.own; });
    if (el('kcount')) el('kcount').textContent = own.length ? 'Открыто: ' + own.length : 'Пока нет курсов';
    var cont = own.filter(function (x) { return x.lessons.length && x.done < x.lessons.length; })[0] || own[0];
    if (el('kcont')) {
      if (cont) {
        var p = pct(cont.done, cont.lessons.length);
        el('kcont').innerHTML = '<div style="flex:1;display:flex;flex-direction:column;gap:10px;width:100%">' +
          '<span style="display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;color:#6E5A69"><span style="width:8px;height:8px;border-radius:50%;background:' + esc(cont.c.color) + '"></span>Продолжить обучение</span>' +
          '<span style="font-family:Unbounded,sans-serif;font-weight:500;font-size:22px;line-height:1.2">' + esc(cont.c.title) + '</span>' +
          '<span style="color:#5A4756">' + (cont.next ? esc(cont.next.title) : 'Уроки скоро появятся') + '</span>' +
          '<span class="pb"><i style="width:' + p + '%;background:' + esc(cont.c.color) + '"></i></span>' +
          '<span style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px"><span style="font-size:14px;color:#6E5A69">' + cont.done + ' из ' + cont.lessons.length + ' уроков</span>' +
          (cont.next ? '<a class="btn" href="/urok?c=' + encodeURIComponent(cont.c.id) + '&l=' + cont.next.id + '" style="background:#2A1626;color:#FFFFFF;text-decoration:none;border-radius:999px;padding:14px 24px;font-weight:700">Продолжить урок</a>' : '') +
          '</span></div>';
      } else {
        el('kcont').innerHTML = '<div style="display:flex;flex-direction:column;gap:10px"><span style="font-family:Unbounded,sans-serif;font-weight:500;font-size:22px">Здесь появятся ваши курсы</span><span style="color:#5A4756">После оплаты курс откроется автоматически. Начните с экспресс-курса или получите медитацию в подарок.</span><span style="display:flex;gap:12px;flex-wrap:wrap"><a href="/#branches" style="background:#2A1626;color:#FFFFFF;text-decoration:none;border-radius:999px;padding:14px 24px;font-weight:700">Выбрать курс</a><a href="/podarunok" style="font-weight:700;color:#6A3FD0;padding:14px 0">Медитация в подарок</a></span></div>';
      }
    }

    if (el('kcourses')) {
      el('kcourses').innerHTML = data.courses.map(function (x) {
        var p = pct(x.done, x.lessons.length);
        var href = x.own ? '/urok?c=' + encodeURIComponent(x.c.id) : (x.c.page || '/');
        return '<a href="' + esc(href) + '" class="card2" style="text-decoration:none;padding:22px;display:flex;flex-direction:column;gap:14px;' + (x.own ? '' : 'border-style:dashed;background:#FBF7F4') + '">' +
          '<span style="display:flex;align-items:center;gap:10px"><span style="width:10px;height:10px;border-radius:50%;background:' + esc(x.c.color) + '"></span><span style="font-size:14px;color:#6E5A69;font-weight:600">' + esc(x.c.subtitle || '') + '</span></span>' +
          '<span style="font-family:Unbounded,sans-serif;font-weight:500;font-size:18px;line-height:1.25">' + esc(x.c.title) + '</span>' +
          (x.own ? '<span class="pb"><i style="width:' + p + '%;background:' + esc(x.c.color) + '"></i></span><span style="display:flex;justify-content:space-between;font-size:15px;font-weight:700"><span>' + p + '%</span><span style="color:#6A3FD0">Открыть</span></span>'
            : '<span style="font-size:15px;font-weight:700;color:#6A3FD0">Узнать о курсе</span>') + '</a>';
      }).join('');
    }

    if (el('klessons')) {
      var list = cont ? cont.lessons.slice(0, 5) : [];
      el('klessons').innerHTML = list.length ? list.map(function (l) {
        var d = data.done[l.id];
        return '<li class="lrow"><span style="width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:' + (d ? '#E6F4EA' : '#FFF1E2') + ';color:' + (d ? '#2F7A4B' : '#B35A00') + ';font-weight:700">' + (d ? '✓' : l.position) + '</span>' +
          '<a href="/urok?c=' + encodeURIComponent(l.course_id) + '&l=' + l.id + '" style="text-decoration:none;font-weight:600">' + esc(l.title) + '</a><span style="font-size:14px;color:#6E5A69">' + (d ? 'Пройдено' : 'Открыть') + '</span></li>';
      }).join('') : '<li style="color:#5A4756;padding:12px 0">Уроков пока нет.</li>';
    }

    var bk = el('bklist');
    if (bk) {
      bk.innerHTML = data.bookings.length ? data.bookings.map(function (b) {
        var st = { new: 'Ожидает подтверждения', confirmed: 'Подтверждено', done: 'Проведено', canceled: 'Отменено' }[b.status] || b.status;
        return '<div style="display:flex;align-items:center;gap:14px;background:#F3EEFC;border-radius:18px;padding:14px 16px;flex-wrap:wrap"><span style="width:12px;height:12px;border-radius:50%;background:' + MOON + '"></span><span style="flex:1;min-width:180px"><strong>' + esc(b.service) + '</strong><br><span style="font-size:14px;color:#5A4756">' + esc(b.day_label) + ', ' + esc(b.time_label) + ' (по Киеву)</span></span><span style="font-size:13px;font-weight:700;background:#FFFFFF;border-radius:999px;padding:6px 12px;color:#8A5A00">' + esc(st) + '</span></div>';
      }).join('') : '<p style="margin:0;color:#5A4756">Записей пока нет. Выберите тета-сессию или диагностику и удобное время.</p>';
    }
  }

  // Lesson page ------------------------------------------------------------
  function embed(url) {
    if (!url) return '';
    var m = url.match(/(?:youtu\.be\/|v=|embed\/|shorts\/)([\w-]{11})/);
    if (m) return '<div style="position:relative;padding-top:56.25%;border-radius:20px;overflow:hidden;background:#000"><iframe src="https://www.youtube-nocookie.com/embed/' + m[1] + '?rel=0" title="Видео урока" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>';
    var v = url.match(/vimeo\.com\/(?:video\/)?(\d+)/);
    if (v) return '<div style="position:relative;padding-top:56.25%;border-radius:20px;overflow:hidden;background:#000"><iframe src="https://player.vimeo.com/video/' + v[1] + '" title="Видео урока" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>';
    return '<video src="' + esc(url) + '" controls playsinline style="width:100%;border-radius:20px;background:#000"></video>';
  }

  function lesson() {
    var q = new URLSearchParams(location.search);
    var cid = q.get('c'), lid = q.get('l');
    sb().then(function (c) {
      return c.auth.getSession().then(function (r) {
        var s = r.data.session;
        if (!s) { location.replace('/reyestratsiia?next=kabinet'); return; }
        return Promise.all([
          c.from('courses').select('*').eq('id', cid).maybeSingle(),
          c.from('lessons').select('*').eq('course_id', cid).order('position'),
          c.from('progress').select('lesson_id').eq('user_id', s.user.id),
        ]).then(function (r2) {
          var course = r2[0].data, ls = r2[1].data || [], done = {};
          (r2[2].data || []).forEach(function (p) { done[p.lesson_id] = true; });
          var box = document.getElementById('ubox');
          if (!course) { box.innerHTML = '<p>Курс не найден. <a href="/kabinet">Вернуться в кабинет</a></p>'; return; }
          if (!ls.length) { box.innerHTML = '<div class="card2" style="padding:28px"><h1 style="margin:0 0 10px;font-family:Unbounded,sans-serif;font-weight:500;font-size:24px">' + esc(course.title) + '</h1><p style="margin:0;color:#5A4756">Уроки этого курса пока закрыты для вас или ещё не добавлены. Если вы оплатили курс, напишите в поддержку в Telegram.</p></div>'; return; }
          var cur = ls.filter(function (l) { return l.id === lid; })[0] || ls.filter(function (l) { return !done[l.id]; })[0] || ls[0];
          var i = ls.indexOf(cur), next = ls[i + 1];
          document.title = cur.title + ' — ' + course.title;
          box.innerHTML = '<div class="ugrid">' +
            '<article style="display:flex;flex-direction:column;gap:18px;min-width:0">' +
            '<a href="/kabinet" style="font-weight:600;color:#6A3FD0;align-self:flex-start">← Кабинет</a>' +
            '<span style="font-size:14px;font-weight:700;color:#6E5A69">' + esc(course.title) + ' · урок ' + (i + 1) + ' из ' + ls.length + '</span>' +
            '<h1 style="margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(24px,3vw,34px);line-height:1.15">' + esc(cur.title) + '</h1>' +
            embed(cur.video_url) +
            (cur.audio_url ? '<audio src="' + esc(cur.audio_url) + '" controls style="width:100%"></audio>' : '') +
            (cur.body ? '<div style="font-size:17px;line-height:1.7;color:#3E2A3A;white-space:pre-wrap">' + esc(cur.body).replace(/(https?:\/\/[^\s<]+)/g, '<a href="$1" target="_blank" rel="noopener" style="color:#6A3FD0;font-weight:700">$1</a>') + '</div>' : '') +
            '<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center">' +
            '<button id="udone" type="button" style="font:inherit;font-weight:700;min-height:52px;padding:0 24px;border-radius:999px;border:none;cursor:pointer;background:' + (done[cur.id] ? '#E6F4EA;color:#2F7A4B' : '#2A1626;color:#FFFFFF') + '">' + (done[cur.id] ? 'Урок пройден ✓' : 'Отметить пройденным') + '</button>' +
            (next ? '<a href="/urok?c=' + encodeURIComponent(cid) + '&l=' + next.id + '" style="font-weight:700;color:#6A3FD0;padding:12px 0">Следующий урок</a>' : '') +
            '</div></article>' +
            '<aside class="card2" style="padding:18px;align-self:start"><div style="font-weight:700;margin-bottom:8px">Уроки курса</div><ol style="margin:0;padding:0;list-style:none">' +
            ls.map(function (l, k) {
              return '<li><a href="/urok?c=' + encodeURIComponent(cid) + '&l=' + l.id + '" style="display:flex;gap:10px;align-items:center;padding:10px 8px;border-radius:12px;text-decoration:none;' + (l.id === cur.id ? 'background:#F3EEFC;font-weight:700' : '') + '"><span style="width:26px;height:26px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;background:' + (done[l.id] ? '#E6F4EA;color:#2F7A4B' : '#FBF7F4;color:#6E5A69') + '">' + (done[l.id] ? '✓' : k + 1) + '</span>' + esc(l.title) + '</a></li>';
            }).join('') + '</ol></aside></div>';
          document.getElementById('udone').addEventListener('click', function () {
            var b = this;
            if (done[cur.id]) return;
            b.disabled = true;
            c.from('progress').upsert({ user_id: s.user.id, lesson_id: cur.id }).then(function (res) {
              b.disabled = false;
              if (res.error) return;
              done[cur.id] = true;
              b.textContent = 'Урок пройден ✓'; b.style.background = '#E6F4EA'; b.style.color = '#2F7A4B';
              if (next) setTimeout(function () { location.href = '/urok?c=' + encodeURIComponent(cid) + '&l=' + next.id; }, 700);
            });
          });
        });
      });
    }).catch(function () {});
  }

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

  function stats(c, s, box, days) {
    days = days || 30;
    var since = days === 'all' ? '2000-01-01' : new Date(Date.now() - days * 864e5).toISOString();
    Promise.all([
      c.from('visits').select('source').gte('created_at', since).limit(20000),
      c.from('leads').select('source').gte('created_at', since).limit(20000),
      c.from('bookings').select('source').gte('created_at', since).limit(20000),
      c.from('orders').select('source,amount,currency').eq('status', 'paid').gte('created_at', since).limit(20000),
    ]).then(function (r) {
      var rows = {}, tot = { v: 0, l: 0, b: 0, o: 0, m: {} };
      function row(k) { k = k || 'direct'; if (k === 'site') k = 'direct'; return rows[k] = rows[k] || { v: 0, l: 0, b: 0, o: 0, m: {} }; }
      (r[0].data || []).forEach(function (x) { row(x.source).v++; tot.v++; });
      (r[1].data || []).forEach(function (x) { row(x.source).l++; tot.l++; });
      (r[2].data || []).forEach(function (x) { row(x.source).b++; tot.b++; });
      (r[3].data || []).forEach(function (x) { var o = row(x.source); o.o++; tot.o++; [o.m, tot.m].forEach(function (m) { m[x.currency] = (m[x.currency] || 0) + Number(x.amount || 0); }); });
      function money(m) { var k = Object.keys(m); return k.length ? k.map(function (c) { return Math.round(m[c]).toLocaleString('ru-RU') + ' ' + c; }).join(' + ') : '—'; }
      function pct(a, b) { return b ? Math.round(a * 100 / b) + '%' : '—'; }
      var list = Object.keys(rows).map(function (k) { return { k: k, d: rows[k] }; }).sort(function (a, b) { return (b.d.v + b.d.l * 5) - (a.d.v + a.d.l * 5); });
      var per = [[7, '7 дней'], [30, '30 дней'], ['all', 'Всё время']].map(function (p) {
        return '<button type="button" data-per="' + p[0] + '" style="font:inherit;font-weight:600;border:1px solid rgba(42,22,38,.15);border-radius:999px;padding:8px 14px;cursor:pointer;background:' + (p[0] === days ? '#2A1626;color:#FFFFFF' : '#FFFFFF;color:#2A1626') + '">' + p[1] + '</button>';
      }).join(' ');
      var card = function (n, t, sub) { return '<div style="background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:18px;padding:16px 18px"><div style="font-size:26px;font-weight:800">' + n + '</div><div style="color:#6E5A69;font-size:14px">' + t + (sub ? '<br><b style="color:#2A1626">' + sub + '</b>' : '') + '</div></div>'; };
      box.innerHTML = '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px">' + per + '</div>' +
        '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:20px">' +
        card(tot.v, 'Посетителей') + card(tot.l, 'Забрали подарок', pct(tot.l, tot.v) + ' от посетителей') + card(tot.b, 'Записались на сессию') + card(tot.o, 'Оплат', money(tot.m)) + '</div>' +
        '<strong style="display:block;margin-bottom:10px">Откуда пришли</strong>' +
        table(list, [['Источник', function (x) { return '<b>' + esc(srcName(x.k)) + '</b>'; }], ['Посетители', function (x) { return x.d.v; }],
          ['Подарок', function (x) { return x.d.l + (x.d.v ? ' <small style="color:#6E5A69">' + pct(x.d.l, x.d.v) + '</small>' : ''); }],
          ['Записи', function (x) { return x.d.b; }], ['Оплаты', function (x) { return x.d.o + (x.d.o ? '<br><small>' + money(x.d.m) + '</small>' : ''); }]]) +
        '<p style="color:#6E5A69;font-size:14px;margin-top:14px">Чтобы точно видеть TikTok и Instagram, ставьте в шапку профиля ссылку с меткой: <b>' + location.origin + '/?utm_source=tiktok</b> или <b>?utm_source=instagram</b>.</p>';
      box.querySelectorAll('[data-per]').forEach(function (b) { b.addEventListener('click', function () { var v = b.getAttribute('data-per'); box.innerHTML = '<p style="color:#6E5A69">Загружаем…</p>'; stats(c, s, box, v === 'all' ? 'all' : Number(v)); }); });
    }).catch(function (e) { box.textContent = e.message; });
  }

  function leads(c, s, box) {
    c.from('leads').select('*').order('created_at', { ascending: false }).limit(300).then(function (r) {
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
      var opts = [['new', 'Новая'], ['confirmed', 'Подтверждена'], ['done', 'Проведена'], ['canceled', 'Отменена']];
      box.innerHTML = table(rows, [['Когда', function (x) { return esc(x.day_label) + ', ' + esc(x.time_label); }], ['Услуга', function (x) { return esc(x.service) + '<br><small>' + esc(x.price) + '</small>'; }],
        ['Кто', function (x) { return esc(x.name) + '<br><small>' + esc(x.contact) + '</small>' + (x.note ? '<br><small style="color:#6E5A69">' + esc(x.note) + '</small>' : ''); }],
        ['Статус', function (x) { return '<select data-bk="' + x.id + '">' + opts.map(function (o) { return '<option value="' + o[0] + '"' + (o[0] === x.status ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') + '</select>'; }]]);
      box.querySelectorAll('[data-bk]').forEach(function (sel) {
        sel.addEventListener('change', function () { c.from('bookings').update({ status: sel.value }).eq('id', sel.getAttribute('data-bk')).then(function () {}); });
      });
    });
  }

  function orders(c, s, box) {
    c.from('orders').select('*').order('created_at', { ascending: false }).limit(200).then(function (r) {
      var rows = r.data || [];
      var paid = rows.filter(function (x) { return x.status === 'paid'; });
      var sum = {};
      paid.forEach(function (x) { sum[x.currency] = (sum[x.currency] || 0) + Number(x.amount); });
      box.innerHTML = '<p style="margin:0 0 14px"><strong>Оплачено:</strong> ' + (Object.keys(sum).map(function (k) { return sum[k] + ' ' + k; }).join(', ') || '0') + '</p>' +
        table(rows, [['Когда', function (x) { return when(x.created_at); }], ['Продукт', function (x) { return esc(x.product_id); }], ['Кто', function (x) { return esc(x.name) + '<br><small>' + esc(x.email) + '</small>'; }],
          ['Сумма', function (x) { return esc(x.amount) + ' ' + esc(x.currency); }], ['Статус', function (x) { return x.status === 'paid' ? '<b style="color:#2F7A4B">Оплачено</b>' : esc(x.status); }]]);
    });
  }

  function students(c, s, box) {
    Promise.all([
      c.from('enrollments').select('course_id,created_at,source,user_id').order('created_at', { ascending: false }).limit(300),
      c.from('profiles').select('id,name,email,telegram_username'),
      c.from('courses').select('id,title').order('position'),
    ]).then(function (r) {
      var people = {};
      (r[1].data || []).forEach(function (p) { people[p.id] = p; });
      var courses = r[2].data || [];
      var title = {}; courses.forEach(function (co) { title[co.id] = co.title; });
      box.innerHTML = '<form id="grant" class="card2" style="padding:18px;display:grid;gap:10px;margin-bottom:18px"><strong>Открыть курс вручную</strong>' +
        '<input class="ainp" name="email" type="email" placeholder="email ученицы" required>' +
        '<select class="ainp" name="course">' + courses.map(function (co) { return '<option value="' + esc(co.id) + '">' + esc(co.title) + '</option>'; }).join('') + '</select>' +
        '<label style="display:flex;gap:8px;align-items:center;font-size:14px"><input type="checkbox" name="notify" checked>Отправить письмо со ссылкой для входа</label>' +
        '<button class="abtn" type="submit">Открыть доступ</button><span id="gmsg" style="font-weight:600"></span></form>' +
        table(r[0].data || [], [['Ученица', function (x) { var p = people[x.user_id] || {}; return esc(p.name || '') + '<br><small>' + esc(p.email && p.email.indexOf('users.noreply') < 0 ? p.email : (p.telegram_username ? '@' + p.telegram_username : '')) + '</small>'; }],
          ['Курс', function (x) { return esc(title[x.course_id] || x.course_id); }], ['С', function (x) { return when(x.created_at); }]]);
      document.getElementById('grant').addEventListener('submit', function (e) {
        e.preventDefault();
        var f = e.target, msg = document.getElementById('gmsg');
        msg.textContent = 'Открываем…';
        api('/api/admin/grant', { email: f.email.value, course: f.course.value, notify: f.notify.checked }, s.access_token)
          .then(function () { msg.textContent = 'Готово, доступ открыт.'; students(c, s, box); })
          .catch(function (x) { msg.textContent = x.message; });
      });
    });
  }

  function lessonsAdmin(c, s, box) {
    c.from('courses').select('id,title').order('position').then(function (r) {
      var courses = r.data || [];
      box.innerHTML = '<select id="acourse" class="ainp" style="margin-bottom:14px">' + courses.map(function (co) { return '<option value="' + esc(co.id) + '">' + esc(co.title) + '</option>'; }).join('') + '</select><div id="alist"></div>';
      var sel = document.getElementById('acourse');
      function load() {
        c.from('lessons').select('*').eq('course_id', sel.value).order('position').then(function (lr) {
          var ls = lr.data || [];
          var list = document.getElementById('alist');
          list.innerHTML = ls.map(function (l) { return form(l); }).join('') + form({ course_id: sel.value, position: ls.length + 1 }, true);
          list.querySelectorAll('form').forEach(function (f) {
            f.addEventListener('submit', function (e) {
              e.preventDefault();
              var row = { course_id: sel.value, position: Number(f.position.value) || 0, title: f.title.value.trim(), video_url: f.video.value.trim() || null, audio_url: f.audio.value.trim() || null, body: f.body.value, is_free: f.free.checked };
              if (!row.title) return;
              var q = f.getAttribute('data-id') ? c.from('lessons').update(row).eq('id', f.getAttribute('data-id')) : c.from('lessons').insert(row);
              q.then(function (res) { if (res.error) alertMsg(f, res.error.message); else load(); });
            });
            var del = f.querySelector('[data-del]');
            if (del) del.addEventListener('click', function () {
              if (!window.confirm('Удалить урок?')) return;
              c.from('lessons').delete().eq('id', f.getAttribute('data-id')).then(load);
            });
          });
        });
      }
      function alertMsg(f, t) { var m = f.querySelector('.amsg'); if (m) m.textContent = t; }
      function form(l, isNew) {
        return '<form class="card2" data-id="' + (l.id || '') + '" style="padding:16px;display:grid;gap:8px;margin-bottom:12px">' +
          '<strong>' + (isNew ? 'Новый урок' : 'Урок ' + esc(l.position)) + '</strong>' +
          '<div style="display:grid;grid-template-columns:80px 1fr;gap:8px"><input class="ainp" name="position" type="number" value="' + esc(l.position) + '" aria-label="Порядок"><input class="ainp" name="title" placeholder="Название урока" value="' + esc(l.title || '') + '"></div>' +
          '<input class="ainp" name="video" placeholder="Ссылка на видео (YouTube, Vimeo или файл)" value="' + esc(l.video_url || '') + '">' +
          '<input class="ainp" name="audio" placeholder="Ссылка на аудио (необязательно)" value="' + esc(l.audio_url || '') + '">' +
          '<textarea class="ainp" name="body" rows="4" placeholder="Текст урока">' + esc(l.body || '') + '</textarea>' +
          '<label style="display:flex;gap:8px;align-items:center;font-size:14px"><input type="checkbox" name="free"' + (l.is_free ? ' checked' : '') + '>Бесплатный (виден всем)</label>' +
          '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><button class="abtn" type="submit">' + (isNew ? 'Добавить' : 'Сохранить') + '</button>' + (isNew ? '' : '<button type="button" data-del style="font:inherit;background:none;border:none;color:#B3261E;font-weight:600;cursor:pointer">Удалить</button>') + '<span class="amsg" style="color:#B3261E"></span></div></form>';
      }
      sel.addEventListener('change', load);
      load();
    });
  }
})();
