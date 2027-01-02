const state = {
  catalog: null,
  activeTab: 'vi',
  expandedBooks: new Set(),
  currentPath: null,
  currentTitle: '',
  bookmarksData: { lastRead: null, bookmarks: [], syncMode: 'local' },
  fontSize: Number(localStorage.getItem('reader_font_size')) || 17
};

const el = {
  sidebar: document.getElementById('sidebar'),
  sidebarContent: document.getElementById('sidebarContent'),
  syncBadge: document.getElementById('syncBadge'),
  bookmarkCount: document.getElementById('bookmarkCount'),
  currentTitle: document.getElementById('currentTitle'),
  switchLangBtn: document.getElementById('switchLangBtn'),
  bookmarkBtn: document.getElementById('bookmarkBtn'),
  resumeBanner: document.getElementById('resumeBanner'),
  resumeTitle: document.getElementById('resumeTitle'),
  resumeBtn: document.getElementById('resumeBtn'),
  readerContainer: document.getElementById('readerContainer')
};

document.documentElement.style.setProperty('--reader-font-size', `${state.fontSize}px`);

async function fetchJSON(url, options) {
  const res = await fetch(url, options);
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

function getCounterpartPath(filePath) {
  if (!filePath) return null;
  if (filePath.startsWith('vi/')) {
    return filePath.replace(/^vi\//, 'en/').replace(/_vi(\/|(?=\.md$))/g, '_en$1');
  }
  if (filePath.startsWith('en/')) {
    return filePath.replace(/^en\//, 'vi/').replace(/_en(\/|(?=\.md$))/g, '_vi$1');
  }
  return null;
}

function getCurrentHeading() {
  const headings = el.readerContainer.querySelectorAll('h1, h2, h3, h4');
  const containerTop = el.readerContainer.getBoundingClientRect().top;
  let current = null;
  for (const h of headings) {
    if (h.getBoundingClientRect().top - containerTop <= 80) {
      current = h.textContent.trim();
    }
  }
  return current;
}

function updateBookmarkButton() {
  if (!state.currentPath) return;
  const isBookmarked = state.bookmarksData.bookmarks.some((b) => b.path === state.currentPath);
  el.bookmarkBtn.classList.toggle('btn-primary', isBookmarked);
  el.bookmarkBtn.textContent = isBookmarked ? '🔖 Đã đánh dấu' : '🔖 Đánh dấu';
}

async function saveBookmarks(nextData) {
  state.bookmarksData = { ...state.bookmarksData, ...nextData };
  el.bookmarkCount.textContent = state.bookmarksData.bookmarks.length;
  try {
    const saved = await fetchJSON('/api/bookmarks', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        lastRead: state.bookmarksData.lastRead,
        bookmarks: state.bookmarksData.bookmarks
      })
    });
    state.bookmarksData = saved;
    el.syncBadge.textContent = `Sync: ${saved.syncMode === 'github' ? 'GitHub (reader-tool)' : 'Local JSON'}`;
  } catch (err) {
    console.error('Failed to save bookmarks:', err);
  }
}

function renderSidebar() {
  if (!state.catalog) return;
  const tab = state.activeTab;

  if (tab === 'bookmarks') {
    const list = state.bookmarksData.bookmarks;
    if (!list.length) {
      el.sidebarContent.innerHTML = '<div class="loading">Chưa có bookmark nào.</div>';
      return;
    }
    el.sidebarContent.innerHTML = '';
    list.forEach((bm, idx) => {
      const row = document.createElement('div');
      row.className = 'bookmark-row';
      const btn = document.createElement('button');
      btn.className = 'bookmark-item';
      btn.innerHTML = `<div><strong>Tên tài liệu:</strong> ${bm.title}</div><div class="bookmark-meta"><strong>Tiêu đề:</strong> ${bm.heading || 'Đầu chương'} • ${Math.round((bm.scrollRatio || 0) * 100)}%</div>`;
      btn.onclick = () => openFile(bm.path, bm.title, bm.scrollRatio);

      const del = document.createElement('button');
      del.className = 'icon-btn';
      del.textContent = '✕';
      del.title = 'Xóa bookmark';
      del.onclick = async () => {
        const next = state.bookmarksData.bookmarks.filter((_, i) => i !== idx);
        await saveBookmarks({ bookmarks: next });
        updateBookmarkButton();
        renderSidebar();
      };

      row.append(btn, del);
      el.sidebarContent.appendChild(row);
    });
    return;
  }

  const cat = state.catalog[tab];
  if (!cat) return;
  el.sidebarContent.innerHTML = '';

  cat.books.forEach((book) => {
    const wrap = document.createElement('div');
    wrap.className = 'book-item';

    const titleBtn = document.createElement('button');
    titleBtn.className = 'book-title';
    const isExpanded = state.expandedBooks.has(book.id);
    titleBtn.textContent = `${isExpanded ? '▾' : '▸'} ${book.title}`;
    titleBtn.onclick = () => {
      if (isExpanded) state.expandedBooks.delete(book.id);
      else state.expandedBooks.add(book.id);
      renderSidebar();
    };
    wrap.appendChild(titleBtn);

    if (isExpanded) {
      book.groups.forEach((group) => {
        if (group.heading) {
          const gh = document.createElement('div');
          gh.className = 'group-heading';
          gh.textContent = group.heading;
          wrap.appendChild(gh);
        }
        group.shards.forEach((shard) => {
          const filePath = `${book.folder}/${shard.file}`;
          const btn = document.createElement('button');
          btn.className = `shard-btn${state.currentPath === filePath ? ' active' : ''}`;
          btn.textContent = shard.title || shard.file;
          btn.onclick = () => openFile(filePath, shard.title || shard.file, 0);
          wrap.appendChild(btn);
        });
      });
    }
    el.sidebarContent.appendChild(wrap);
  });

  if (cat.standalone.length) {
    const gh = document.createElement('div');
    gh.className = 'group-heading';
    gh.textContent = 'Tài liệu đơn lẻ';
    el.sidebarContent.appendChild(gh);

    cat.standalone.forEach((item) => {
      const btn = document.createElement('button');
      btn.className = `shard-btn${state.currentPath === item.path ? ' active' : ''}`;
      btn.textContent = item.title;
      btn.onclick = () => openFile(item.path, item.title, 0);
      el.sidebarContent.appendChild(btn);
    });
  }
}

async function openFile(filePath, title, scrollRatio = 0) {
  el.readerContainer.innerHTML = '<div class="loading">Đang tải nội dung...</div>';
  try {
    const data = await fetchJSON(`/api/file?path=${encodeURIComponent(filePath)}`);
    state.currentPath = filePath;
    state.currentTitle = title || filePath.split('/').pop();
    el.currentTitle.textContent = state.currentTitle;
    el.bookmarkBtn.classList.remove('hidden');
    updateBookmarkButton();

    const counterpart = getCounterpartPath(filePath);
    if (counterpart) {
      el.switchLangBtn.classList.remove('hidden');
      el.switchLangBtn.onclick = () => openFile(counterpart, state.currentTitle, 0);
    } else {
      el.switchLangBtn.classList.add('hidden');
    }

    const rewritten = data.content.replace(/(!\[[^\]]*\]\()(?:\.\.\/)*assets\/images\/([^)]+)\)/g, '$1/api/image?path=assets/images/$2)');
    const html = DOMPurify.sanitize(marked.parse(rewritten));
    el.readerContainer.innerHTML = `<div class="reader-content">${html}</div>`;

    requestAnimationFrame(() => {
      const maxScroll = el.readerContainer.scrollHeight - el.readerContainer.clientHeight;
      el.readerContainer.scrollTop = maxScroll > 0 ? maxScroll * scrollRatio : 0;
    });

    el.resumeBanner.classList.add('hidden');
    el.sidebar.classList.remove('open');
    renderSidebar();

    await saveBookmarks({
      lastRead: {
        path: filePath,
        title: state.currentTitle,
        scrollRatio,
        updatedAt: new Date().toISOString()
      }
    });
  } catch (err) {
    el.readerContainer.innerHTML = `<div class="empty-state">Không thể mở file: ${err.message}</div>`;
  }
}

el.bookmarkBtn.onclick = async () => {
  if (!state.currentPath) return;
  const existingIdx = state.bookmarksData.bookmarks.findIndex((b) => b.path === state.currentPath);
  const next = [...state.bookmarksData.bookmarks];

  if (existingIdx >= 0) {
    next.splice(existingIdx, 1);
  } else {
    const maxScroll = el.readerContainer.scrollHeight - el.readerContainer.clientHeight;
    const scrollRatio = maxScroll > 0 ? el.readerContainer.scrollTop / maxScroll : 0;
    const heading = getCurrentHeading();
    next.unshift({
      path: state.currentPath,
      title: state.currentTitle,
      heading,
      scrollRatio,
      updatedAt: new Date().toISOString()
    });
  }

  await saveBookmarks({ bookmarks: next });
  updateBookmarkButton();
  if (state.activeTab === 'bookmarks') renderSidebar();
};

document.querySelectorAll('.tab').forEach((btn) => {
  btn.onclick = () => {
    document.querySelectorAll('.tab').forEach((t) => t.classList.remove('active'));
    btn.classList.add('active');
    state.activeTab = btn.dataset.tab;
    renderSidebar();
  };
});

document.getElementById('openSidebarBtn').onclick = () => el.sidebar.classList.add('open');
document.getElementById('closeSidebarBtn').onclick = () => el.sidebar.classList.remove('open');
document.getElementById('themeBtn').onclick = () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
};
document.getElementById('fontUpBtn').onclick = () => {
  state.fontSize = Math.min(26, state.fontSize + 1);
  localStorage.setItem('reader_font_size', state.fontSize);
  document.documentElement.style.setProperty('--reader-font-size', `${state.fontSize}px`);
};
document.getElementById('fontDownBtn').onclick = () => {
  state.fontSize = Math.max(13, state.fontSize - 1);
  localStorage.setItem('reader_font_size', state.fontSize);
  document.documentElement.style.setProperty('--reader-font-size', `${state.fontSize}px`);
};

async function init() {
  try {
    const [catalog, bookmarks] = await Promise.all([
      fetchJSON('/api/books'),
      fetchJSON('/api/bookmarks')
    ]);
    state.catalog = catalog;
    state.bookmarksData = bookmarks;
    el.bookmarkCount.textContent = (bookmarks.bookmarks || []).length;
    el.syncBadge.textContent = `Sync: ${bookmarks.syncMode === 'github' ? 'GitHub (reader-tool)' : 'Local JSON'}`;

    if (bookmarks.lastRead?.path) {
      el.resumeTitle.textContent = bookmarks.lastRead.title;
      el.resumeBanner.classList.remove('hidden');
      el.resumeBtn.onclick = () => openFile(bookmarks.lastRead.path, bookmarks.lastRead.title, bookmarks.lastRead.scrollRatio || 0);
    }
    renderSidebar();
  } catch (err) {
    el.sidebarContent.innerHTML = `<div class="loading">Lỗi tải dữ liệu: ${err.message}</div>`;
  }
}

init();
