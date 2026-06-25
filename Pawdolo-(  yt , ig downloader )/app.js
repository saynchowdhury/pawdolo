/* ============================
   PAWDOLO — app.js
   Full interaction logic
   ============================ */
(function () {
    'use strict';

    /* ── ELEMENTS ── */
    const urlInput = document.getElementById('url-input');
    const analyzeBtn = document.getElementById('analyze-btn');
    const loaderPanel = document.getElementById('loader-panel');
    const loaderFill = document.getElementById('loader-fill');
    const loaderSteps = document.querySelectorAll('.loader-steps .step');
    const resultPanel = document.getElementById('result-panel');
    const errorPanel = document.getElementById('error-panel');
    const detectedPlat = document.getElementById('detected-platform');
    const tabs = document.querySelectorAll('.platform-tabs .tab');
    const cursorRing = document.getElementById('cursor-ring');
    const cursorDot = document.getElementById('cursor-dot');

    /* ── CURSOR ── */
    let mouseX = 0, mouseY = 0;
    let ringX = 0, ringY = 0;
    const RING_LAG = 0.12;

    document.addEventListener('mousemove', e => {
        mouseX = e.clientX;
        mouseY = e.clientY;
        if (cursorDot) {
            cursorDot.style.left = mouseX + 'px';
            cursorDot.style.top = mouseY + 'px';
        }
    });

    function animateCursor() {
        ringX += (mouseX - ringX) * RING_LAG;
        ringY += (mouseY - ringY) * RING_LAG;
        if (cursorRing) {
            cursorRing.style.left = ringX + 'px';
            cursorRing.style.top = ringY + 'px';
        }
        requestAnimationFrame(animateCursor);
    }
    animateCursor();
    renderHistory();

    document.querySelectorAll('button, a, input, .tab, .dl-btn, .format-card, .step-card, .brand, .nav-link').forEach(el => {
        el.addEventListener('mouseenter', () => cursorRing && cursorRing.classList.add('hovered'));
        el.addEventListener('mouseleave', () => cursorRing && cursorRing.classList.remove('hovered'));
    });

    /* ── BRAND GLITCH ── */
    const brandName = document.querySelector('.brand-name');
    if (brandName) {
        const BRAND = 'PAWDOLO';
        const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$';
        brandName.addEventListener('mouseenter', () => {
            let frame = 0;
            const max = BRAND.length * 4;
            const iv = setInterval(() => {
                brandName.textContent = BRAND.split('').map((ch, i) => {
                    if (i < Math.floor(frame / 4)) return BRAND[i];
                    return chars[Math.floor(Math.random() * chars.length)];
                }).join('');
                frame++;
                if (frame > max) { brandName.textContent = BRAND; clearInterval(iv); }
            }, 30);
        });
    }

    /* ── PLATFORM TABS ── */
    let activePlatform = 'auto';
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => { t.classList.remove('active'); t.setAttribute('aria-selected', 'false'); });
            tab.classList.add('active');
            tab.setAttribute('aria-selected', 'true');
            activePlatform = tab.dataset.platform;
        });
    });

    /* ── URL TYPE DETECTION ── */
    function detectPlatform(url) {
        if (!url) return null;
        if (/youtube\.com|youtu\.be/.test(url)) return 'YOUTUBE';
        if (/instagram\.com/.test(url)) return 'INSTAGRAM';
        if (/spotify\.com/.test(url)) return 'SPOTIFY';
        return null;
    }

    urlInput.addEventListener('input', () => {
        const plat = detectPlatform(urlInput.value);
        detectedPlat.textContent = plat ? `[ ${plat} DETECTED ]` : '';
        if (plat === 'SPOTIFY') detectedPlat.style.color = 'var(--spotify)';
        else detectedPlat.style.color = 'var(--accent)';
    });

    /* ── SPOTIFY METADATA BRIDGE ── */
    async function fetchSpotifyMeta(url) {
        try {
            // Using Local Proxy for Spotify oEmbed
            const response = await fetch(`/api/spotify-meta?url=${encodeURIComponent(url)}`);
            if (!response.ok) throw new Error('Spotify API link handshake failed.');
            return await response.json();
        } catch (e) {
            console.error('Spotify Metadata Error:', e);
            return null;
        }
    }

    async function fetchSpotifyPlaylistTracks(url) {
        const id = url.match(/\/playlist\/([a-zA-Z0-9]+)/)?.[1];
        if (!id) return null;

        try {
            const tokenRes = await fetch('/api/spotify-token');
            const tokenData = await tokenRes.json();
            const token = tokenData.accessToken;

            const tracksRes = await fetch(`/api/spotify-v1/playlists/${id}/tracks?limit=50`, {
                headers: { 'Authorization': `Bearer ${token}` }
            });
            const data = await tracksRes.json();
            return data.items.map(item => ({
                name: item.track.name,
                artist: item.track.artists[0].name,
                id: item.track.id
            }));
        } catch (e) {
            console.error('Playlist Extraction Error:', e);
            return null;
        }
    }

    /* ── HISTORY TRACKER ── */
    function saveToHistory(title, plat, type) {
        let history = JSON.parse(localStorage.getItem('pawdolo_history') || '[]');
        const entry = { title, plat, type, time: Date.now() };
        history = [entry, ...history.filter(h => h.title !== title)].slice(0, 5);
        localStorage.setItem('pawdolo_history', JSON.stringify(history));
        renderHistory();
    }

    function renderHistory() {
        const histContainer = document.getElementById('history-panel');
        if (!histContainer) return;

        const history = JSON.parse(localStorage.getItem('pawdolo_history') || '[]');
        if (history.length === 0) {
            histContainer.innerHTML = '<div class="history-empty">NO_RECENT_EXTRACTIONS</div>';
            return;
        }

        histContainer.innerHTML = history.map(h => `
            <div class="history-item">
                <span class="history-plat">[${h.plat}]</span>
                <span class="history-title">${h.title}</span>
                <span class="history-type">${h.type}</span>
            </div>
        `).join('');
    }
    window.renderHistory = renderHistory;

    /* ── SPOTIFY METADATA BRIDGE ── */
    function setStep(index) {
        loaderSteps.forEach((s, i) => {
            s.classList.remove('active', 'done');
            if (i < index) s.classList.add('done');
            if (i === index) s.classList.add('active');
        });
    }

    async function runLoader() {
        loaderPanel.classList.add('visible');
        loaderFill.style.width = '0%';

        const stages = [0, 30, 65, 90, 100];
        const delays = [0, 500, 800, 600, 400];

        for (let i = 0; i < stages.length; i++) {
            await sleep(delays[i]);
            loaderFill.style.width = stages[i] + '%';
            if (i < loaderSteps.length) setStep(i);
        }
    }

    /* ── ERROR HANDLING ── */
    function showError(msg) {
        if (!errorPanel) return;
        errorPanel.textContent = msg;
        errorPanel.classList.add('visible');
        errorPanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function clearError() {
        if (!errorPanel) return;
        errorPanel.textContent = '';
        errorPanel.classList.remove('visible');
    }

    window.onerror = function (msg, url, line, col, error) {
        showError(`SYS_ERR // ${msg} (at ${line}:${col})`);
        return false;
    };

    /* ── MAIN ANALYZE ── */
    analyzeBtn.addEventListener('click', handleAnalyze);
    urlInput.addEventListener('keydown', e => { if (e.key === 'Enter') handleAnalyze(); });

    async function handleAnalyze() {
        try {
            clearError();
            resultPanel.innerHTML = '';
            resultPanel.classList.remove('visible');

            const url = urlInput.value.trim();
            if (!url) { showError('ERR_01 // NO_TARGET — Paste a URL first.'); return; }

            const platform = detectPlatform(url);
            if (!platform && activePlatform === 'auto') {
                showError('ERR_02 // UNRECOGNIZED_HOST — Use a YouTube, Instagram, or Spotify link.'); return;
            }

            const resolvedPlatform = platform || activePlatform.toUpperCase();
            const isPlaylist = url.includes('/playlist/');

            /* Lock UI */
            analyzeBtn.classList.add('loading');
            analyzeBtn.disabled = true;
            analyzeBtn.querySelector('.btn-text').textContent = isPlaylist ? 'EXTRACTING LIST...' : 'ANALYZING...';

            let spotifyData = null;
            let playlistTracks = null;

            if (resolvedPlatform === 'SPOTIFY') {
                spotifyData = await fetchSpotifyMeta(url);
                if (!spotifyData && !isPlaylist) {
                    throw new Error('Could not retrieve Spotify metadata. Check the link.');
                }
                if (isPlaylist) {
                    playlistTracks = await fetchSpotifyPlaylistTracks(url);
                    if (!playlistTracks) throw new Error('Could not extract playlist tracks.');
                }
            }

            // If YouTube, try to validate ID
            if (resolvedPlatform === 'YOUTUBE' && !getYouTubeID(url)) {
                throw new Error('Invalid YouTube URL format.');
            }

            await runLoader();
            await sleep(300);

            loaderPanel.classList.remove('visible');
            resultPanel.classList.add('visible');
            renderResult(resolvedPlatform, url, spotifyData, playlistTracks);

        } catch (e) {
            console.error('Analyze Error:', e);
            showError(`ERR_03 // ${e.message || 'EXTRACTION_FAILED — Please try again.'}`);
        } finally {
            analyzeBtn.classList.remove('loading');
            analyzeBtn.disabled = false;
            analyzeBtn.querySelector('.btn-text').textContent = 'ANALYZE';
        }
    }

    /* ── DOWNLOAD TRIGGER (LOADER.TO INTEGRATION) ── */
    async function initiateTransfer(btn, fmt, quality, sourceUrl, isSearch = false) {
        const label = btn.querySelector('.dl-label');
        const meta = btn.querySelector('.dl-meta');

        btn.classList.add('downloading');
        label.textContent = isSearch ? `SEARCHING_SOURCES...` : `INITIATING_${fmt}...`;
        meta.textContent = isSearch ? `Finding matching audio node...` : 'Contacting extraction node...';

        try {
            // 1. Initiate Download Job
            const fValue = fmt === 'MP3' ? 'mp3' : quality.replace('P', '').toLowerCase();
            const initUrl = `/api/proxy/download.php?url=${encodeURIComponent(sourceUrl)}&format=${fValue}`;

            const initResponse = await fetch(initUrl);
            if (!initResponse.ok) throw new Error(`Init failed: ${initResponse.status}`);

            const initData = await initResponse.json();
            if (!initData.success) throw new Error(initData.text || 'API Initialization Error');

            const jobId = initData.id;
            let isComplete = false;
            let downloadUrl = '';
            let retries = 0;
            const maxRetries = 60; // Max 2 minutes

            // 2. Polling Loop
            while (!isComplete && retries < maxRetries) {
                await sleep(2000); // Wait 2s
                retries++;

                const progressUrl = `/api/proxy/progress.php?id=${jobId}`;
                const progressResponse = await fetch(progressUrl);
                if (!progressResponse.ok) continue;

                const progressData = await progressResponse.json();

                if (progressData.success) {
                    if (progressData.progress === 1000) {
                        isComplete = true;
                        downloadUrl = progressData.download_url;
                    } else {
                        const percent = (progressData.progress / 10).toFixed(1);
                        label.textContent = isSearch ? `MATCHING_STREAMS (${percent}%)` : `POLLING_${fmt} (${percent}%)`;
                        meta.textContent = progressData.text || 'Extracting streams...';
                    }
                } else {
                    throw new Error(progressData.text || 'Polling Error');
                }
            }

            if (!isComplete) throw new Error('Polling timeout exceeded.');

            // 3. Success
            label.textContent = `COMPLETE ✓`;
            meta.textContent = `${fmt} ${quality} — Ready! (Auto-redirect initiated)`;
            btn.classList.remove('downloading');
            btn.classList.add('done');
            btn.style.borderColor = 'rgba(0, 255, 65, 0.35)';

            // Trigger Download
            const a = document.createElement('a');
            a.href = downloadUrl;
            a.target = '_blank';
            a.download = '';
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);

        } catch (error) {
            console.error('Extraction Error:', error);
            label.textContent = `ERROR!`;
            meta.textContent = error.message;
            btn.classList.remove('downloading');
            btn.classList.add('error');
            btn.style.borderColor = 'rgba(255, 0, 0, 0.35)';
        }
    }

    /* ── URL ID EXTRACTORS ── */
    function getYouTubeID(url) {
        const reg = /(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^"&?\/\s]{11})/;
        const match = url.match(reg);
        return match ? match[1] : null;
    }

    /* ── RENDER RESULT ── */
    function renderResult(platform, url, spotifyData = null, playlistTracks = null) {
        const shortUrl = url.length > 50 ? url.slice(0, 50) + '...' : url;
        const isYT = platform === 'YOUTUBE';
        const isSP = platform === 'SPOTIFY';

        const mp4Options = isYT
            ? [{ q: '1080P', note: 'Full HD · H.264 Codec' }, { q: '720P', note: 'HD Ready' }, { q: '480P', note: 'Standard Definition' }]
            : (isSP ? [] : [{ q: 'HD', note: 'Original Quality · MP4' }]);

        const mp3Options = [
            { q: '320K', note: 'Highest quality audio' },
            { q: '128K', note: 'Compact, great for speech' },
        ];

        const hifiOptions = [
            { q: 'FLAC', note: 'Lossless Hi-Res Audio', type: 'audio' },
            { q: 'WAV', note: 'Uncompressed PCM', type: 'audio' }
        ];

        let previewHTML = '';
        if (isYT) {
            const ytId = getYouTubeID(url);
            if (ytId) {
                previewHTML = `
                    <div class="video-preview-container">
                        <iframe 
                            src="https://www.youtube.com/embed/${ytId}" 
                            frameborder="0" 
                            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                            allowfullscreen>
                        </iframe>
                    </div>
                `;
            }
        } else if (isSP && spotifyData) {
            const subtitle = playlistTracks ? `${playlistTracks.length} TRACKS READY` : `BY ${spotifyData.author_name.toUpperCase()}`;
            previewHTML = `
                <div class="spotify-preview-card" style="background: var(--surface); border: 1px solid var(--spotify-dim); padding: 1.5rem; display: flex; gap: 1.5rem; margin-bottom: 2rem; border-radius: 4px; border-left: 4px solid var(--spotify);">
                    <img src="${spotifyData.thumbnail_url}" alt="Album Art" style="width: 120px; height: 120px; object-fit: cover; border-radius: 2px;">
                    <div style="display: flex; flex-direction: column; justify-content: center;">
                        <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.25rem;">
                            <h3 style="font-family: var(--font-d); font-size: 1.4rem; color: var(--text);">${spotifyData.title}</h3>
                            ${!playlistTracks ? '<span class="hifi-badge">HIFI</span>' : ''}
                        </div>
                        <p style="color: var(--spotify); font-size: 0.8rem; letter-spacing: 1px;">${subtitle}</p>
                        <div style="margin-top: 1rem; font-size: 0.65rem; color: var(--muted); border: 1px solid var(--border); padding: 4px 8px; display: inline-block;">${playlistTracks ? 'PLAYLIST_DETECTED' : 'READY_FOR_UPCONVERSION'}</div>
                    </div>
                </div>
            `;

            if (playlistTracks) {
                previewHTML += `
                    <div class="tracklist-container" style="margin-bottom: 2rem; border: 1px solid var(--border); background: #0c0c0c;">
                        <div style="padding: 0.75rem 1rem; border-bottom: 1px solid var(--border); font-size: 0.65rem; color: var(--muted); letter-spacing: 2px; display: flex; justify-content: space-between; align-items: center;">
                            <span>TRACKLIST_SEQUENCE</span>
                            <div class="batch-options" style="display: flex; gap: 1rem; align-items: center;">
                                <label style="font-size: 0.6rem; color: var(--muted);">GLOBAL_QUALITY:</label>
                                <select id="playlist-quality" style="background: var(--surface); color: var(--text); border: 1px solid var(--border); font-size: 0.6rem; padding: 2px 4px; font-family: var(--font-m);">
                                    <option value="MP3|320K">MP3 320K</option>
                                    <option value="MP3|128K">MP3 128K</option>
                                    <option value="FLAC|FLAC">FLAC Lossless</option>
                                    <option value="WAV|WAV">WAV Lossless</option>
                                </select>
                            </div>
                        </div>
                        <div class="tracklist-scroll" style="max-height: 400px; overflow-y: auto;">
                            ${playlistTracks.map((t, idx) => `
                                <div class="track-row" style="display: flex; align-items: center; justify-content: space-between; padding: 0.75rem 1rem; border-bottom: 1px solid #151515; gap: 1rem; transition: 0.2s;">
                                    <div style="display: flex; align-items: center; gap: 1rem; flex: 1; overflow: hidden;">
                                        <span style="font-size: 0.6rem; color: var(--muted);">${(idx + 1).toString().padStart(2, '0')}</span>
                                        <div style="overflow: hidden;">
                                            <div style="font-size: 0.85rem; color: var(--text); white-space: nowrap; text-overflow: ellipsis; overflow: hidden;">${t.name}</div>
                                            <div style="font-size: 0.7rem; color: var(--muted);">${t.artist}</div>
                                        </div>
                                    </div>
                                    <div class="item-actions" style="display: flex; align-items: center; gap: 0.5rem;">
                                        <button class="mini-dl-btn" data-track="${t.name} - ${t.artist}" style="padding: 6px 12px; border: 1px solid var(--border); font-size: 0.65rem; transition: 0.2s; background: transparent; color: var(--text); border-radius: 2px;">EXTRACT</button>
                                    </div>
                                </div>
                            `).join('')}
                        </div>
                    </div>
                `;
            }
        } else {
            previewHTML = `
                <div class="video-preview-placeholder">
                    <span>${isSP ? 'METADATA_UNAVAILABLE' : 'PREVIEW_NOT_ENCRYPTED_FOR_IG'}</span>
                </div>
            `;
        }

        resultPanel.innerHTML = `
            <div class="result-inner">
                <div class="result-meta">
                    <span class="platform-chip" style="${isSP ? 'border-color: var(--spotify); color: var(--spotify);' : ''}">[ ${platform} ] ${playlistTracks ? 'PLAYLIST' : ''}</span>
                    <span class="url-label">${shortUrl}</span>
                </div>
                ${previewHTML}
                <div class="result-sections-grid" style="display: grid; gap: 1rem;">
                    <div class="result-actions-section">
                        <div style="font-size: 0.6rem; color: var(--muted); letter-spacing: 2px; margin-bottom: 0.75rem;">COMPRESSED_MODES</div>
                        <div class="result-actions" id="result-actions" ${playlistTracks ? 'style="display:none;"' : ''}></div>
                    </div>
                    ${!isSP || !playlistTracks ? `
                    <div class="result-hifi-section">
                        <div style="font-size: 0.6rem; color: var(--hifi); letter-spacing: 2px; margin-bottom: 0.75rem;">LOSSLESS_HIFI_MODES</div>
                        <div class="result-actions hifi-actions" id="hifi-actions" style="background: var(--hifi-dim); border: 1px solid var(--hifi);"></div>
                    </div>` : ''}
                </div>
            </div>
        `;

        // Save to history
        const historyTitle = spotifyData ? spotifyData.title : (isYT ? "YouTube Extraction" : "Instagram Media");
        saveToHistory(historyTitle, platform, playlistTracks ? 'PLAYLIST' : 'SINGLE');

        if (playlistTracks) {
            const qualitySelect = resultPanel.querySelector('#playlist-quality');
            resultPanel.querySelectorAll('.mini-dl-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    const [fmt, qual] = qualitySelect.value.split('|');
                    const trackInfo = btn.dataset.track;
                    btn.textContent = 'INIT...';
                    btn.disabled = true;
                    btn.style.borderColor = 'var(--accent)';
                    initiateTransfer(btn, fmt, qual, trackInfo, true).finally(() => {
                        btn.disabled = false;
                        if (!btn.classList.contains('done') && !btn.classList.contains('error')) {
                            btn.textContent = 'EXTRACT';
                        }
                    });
                });
            });
        }

        const actionsContainer = resultPanel.querySelector('#result-actions');
        const hifiContainer = resultPanel.querySelector('#hifi-actions');

        mp4Options.forEach(o => {
            const btn = document.createElement('button');
            btn.className = 'dl-btn';
            btn.innerHTML = `
                <span class="dl-format">// MP4_VIDEO</span>
                <span class="dl-label">DOWNLOAD ${o.q}</span>
                <span class="dl-meta">${o.note}</span>
            `;
            btn.addEventListener('click', () => initiateTransfer(btn, 'MP4', o.q, url));
            btn.addEventListener('mouseenter', () => cursorRing && cursorRing.classList.add('hovered'));
            btn.addEventListener('mouseleave', () => cursorRing && cursorRing.classList.remove('hovered'));
            actionsContainer.appendChild(btn);
        });

        mp3Options.forEach(o => {
            const btn = document.createElement('button');
            btn.className = 'dl-btn';
            btn.innerHTML = `
                <span class="dl-format">// MP3_AUDIO</span>
                <span class="dl-label">EXTRACT ${o.q}BPS</span>
                <span class="dl-meta">${isSP ? 'Spotify Search Match' : o.note}</span>
            `;
            const source = isSP && spotifyData ? spotifyData.title + ' ' + spotifyData.author_name : url;
            btn.addEventListener('click', () => initiateTransfer(btn, 'MP3', o.q, source, isSP));
            btn.addEventListener('mouseenter', () => cursorRing && cursorRing.classList.add('hovered'));
            btn.addEventListener('mouseleave', () => cursorRing && cursorRing.classList.remove('hovered'));
            actionsContainer.appendChild(btn);
        });

        if (hifiContainer) {
            hifiOptions.forEach(o => {
                const btn = document.createElement('button');
                btn.className = 'dl-btn hifi';
                btn.style.background = 'transparent';
                btn.innerHTML = `
                    <span class="dl-format" style="color: var(--hifi);">// LOSSLESS_${o.q}</span>
                    <span class="dl-label">EXTRACT ${o.q}</span>
                    <span class="dl-meta">${o.note}</span>
                `;
                const source = isSP && spotifyData ? spotifyData.title + ' ' + spotifyData.author_name : url;
                btn.addEventListener('click', () => initiateTransfer(btn, o.q, o.q, source, isSP));
                btn.addEventListener('mouseenter', () => cursorRing && cursorRing.classList.add('hovered'));
                btn.addEventListener('mouseleave', () => cursorRing && cursorRing.classList.remove('hovered'));
                hifiContainer.appendChild(btn);
            });
        }

        resultPanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    /* ── SLEEP HELPER ── */
    function sleep(ms) { return new Promise(res => setTimeout(res, ms)); }

})(); /* IIFE end */
