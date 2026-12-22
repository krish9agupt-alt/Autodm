from flask import Flask, Response

app = Flask(__name__)

HTML_CONTENT = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Giveaway Challenge • @brand_local_boy90</title>
  <style>
    :root {
      --purple: #6B587C;
      --purple-light: #836E96;
      --charcoal: #2C2830;
      --charcoal-dark: #1F1C22;
      --gold: #F3BF4C;
      --gold-dark: #D49E2A;
      --text: #F7F4F9;
      --text-muted: #B9B1C2;
      --border: rgba(243, 191, 76, 0.25);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      background: radial-gradient(circle at top, #3e3447 0%, var(--charcoal) 48%, var(--charcoal-dark) 100%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 18px 14px 48px;
      overflow-x: hidden;
    }

    #confettiCanvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 999;
    }

    .app {
      width: 100%;
      max-width: 440px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* Profile Header (5-tap trigger for hidden admin) */
    .profile-card {
      background: linear-gradient(145deg, rgba(107, 88, 124, 0.42), rgba(44, 40, 48, 0.92));
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      cursor: pointer;
      user-select: none;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    }

    .avatar-ring {
      width: 72px;
      height: 72px;
      border-radius: 50%;
      padding: 3px;
      background: linear-gradient(135deg, var(--gold), var(--purple), var(--gold));
      flex-shrink: 0;
    }

    .avatar-ring img,
    .avatar-ring svg {
      width: 100%;
      height: 100%;
      border-radius: 50%;
      object-fit: cover;
      display: block;
      background: var(--charcoal-dark);
    }

    .profile-info {
      min-width: 0;
      flex: 1;
    }

    .badge {
      display: inline-block;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: var(--charcoal-dark);
      background: var(--gold);
      padding: 3px 8px;
      border-radius: 999px;
      margin-bottom: 5px;
    }

    .profile-name {
      font-size: 18px;
      font-weight: 800;
      color: var(--text);
      line-height: 1.2;
    }

    .profile-handle {
      font-size: 13px;
      color: var(--gold);
      font-weight: 600;
      margin-top: 2px;
    }

    .profile-stats {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    .profile-bio {
      font-size: 12px;
      color: #E5DFEB;
      margin-top: 6px;
      line-height: 1.35;
    }

    /* Main Game Card */
    .card {
      background: rgba(44, 40, 48, 0.92);
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 22px 18px;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
      text-align: center;
    }

    .player-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(107, 88, 124, 0.38);
      border: 1px solid rgba(255, 255, 255, 0.12);
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      color: var(--text);
      margin-bottom: 14px;
    }

    .target-box {
      background: linear-gradient(135deg, rgba(107, 88, 124, 0.35), rgba(31, 28, 34, 0.7));
      border: 1px dashed rgba(243, 191, 76, 0.45);
      border-radius: 16px;
      padding: 14px;
      margin-bottom: 18px;
    }

    .target-label {
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 1px;
      color: var(--text-muted);
      margin-bottom: 4px;
    }

    .target-value {
      font-size: 24px;
      font-weight: 800;
      color: var(--text);
    }

    .target-value span {
      color: var(--gold);
    }

    .prize-tag {
      display: inline-block;
      margin-top: 8px;
      background: rgba(243, 191, 76, 0.16);
      border: 1px solid var(--gold);
      color: var(--gold);
      font-weight: 800;
      font-size: 15px;
      padding: 5px 14px;
      border-radius: 999px;
    }

    .timer-display {
      font-family: "SF Mono", "Roboto Mono", ui-monospace, monospace;
      font-size: 56px;
      font-weight: 900;
      letter-spacing: 1px;
      color: var(--gold);
      text-shadow: 0 0 24px rgba(243, 191, 76, 0.25);
      margin: 12px 0 20px;
      font-variant-numeric: tabular-nums;
    }

    .btn {
      width: 100%;
      border: none;
      border-radius: 16px;
      padding: 16px 20px;
      font-size: 17px;
      font-weight: 800;
      letter-spacing: 0.6px;
      text-transform: uppercase;
      cursor: pointer;
      transition: transform 0.12s ease, opacity 0.2s ease, background 0.2s ease;
    }

    .btn:active {
      transform: scale(0.97);
    }

    .btn-gold {
      background: linear-gradient(135deg, var(--gold), var(--gold-dark));
      color: var(--charcoal-dark);
      box-shadow: 0 8px 20px rgba(243, 191, 76, 0.28);
    }

    .btn-stop {
      background: linear-gradient(135deg, var(--purple-light), var(--purple));
      color: var(--text);
      border: 2px solid var(--gold);
      box-shadow: 0 8px 22px rgba(107, 88, 124, 0.5);
    }

    .btn-secondary {
      background: rgba(107, 88, 124, 0.35);
      color: var(--text);
      border: 1px solid rgba(255, 255, 255, 0.14);
      padding: 12px 16px;
      font-size: 14px;
    }

    .btn:disabled {
      opacity: 0.5;
      cursor: not-allowed;
      transform: none;
    }

    .result-box {
      margin-top: 16px;
      padding: 14px;
      border-radius: 14px;
      background: rgba(31, 28, 34, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.1);
      display: none;
    }

    .result-box.show {
      display: block;
    }

    .result-title {
      font-size: 18px;
      font-weight: 800;
      margin-bottom: 6px;
    }

    .result-desc {
      font-size: 13px;
      color: var(--text-muted);
      line-height: 1.45;
    }

    .whatsapp-btn {
      display: inline-block;
      margin-top: 12px;
      text-decoration: none;
      background: #25D366;
      color: #0b2413;
      font-weight: 800;
      font-size: 14px;
      padding: 10px 18px;
      border-radius: 12px;
    }

    .status-note {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 12px;
    }

    /* Leaderboard */
    .leaderboard-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
      text-align: left;
    }

    .leaderboard-title {
      font-size: 16px;
      font-weight: 800;
      color: var(--gold);
    }

    .leaderboard-sub {
      font-size: 11px;
      color: var(--text-muted);
    }

    .lb-list {
      max-height: 290px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .lb-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: rgba(31, 28, 34, 0.72);
      border: 1px solid rgba(107, 88, 124, 0.35);
      border-radius: 12px;
      padding: 10px 12px;
      font-size: 13px;
    }

    .lb-item.winner {
      border-color: var(--gold);
      background: rgba(243, 191, 76, 0.12);
    }

    .lb-left {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .lb-rank {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: var(--purple);
      color: var(--text);
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .lb-item.winner .lb-rank {
      background: var(--gold);
      color: var(--charcoal-dark);
    }

    .lb-name {
      font-weight: 700;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 150px;
    }

    .lb-right {
      text-align: right;
      font-family: ui-monospace, monospace;
      font-size: 12px;
      color: var(--gold);
    }

    .lb-diff {
      display: block;
      font-size: 10px;
      color: var(--text-muted);
    }

    /* Modals */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(18, 15, 22, 0.88);
      backdrop-filter: blur(6px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      z-index: 100;
    }

    .modal-backdrop.open {
      display: flex;
    }

    .modal {
      width: 100%;
      max-width: 400px;
      max-height: 90vh;
      overflow-y: auto;
      background: var(--charcoal);
      border: 1px solid var(--gold);
      border-radius: 22px;
      padding: 22px 18px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
    }

    .modal h2 {
      font-size: 20px;
      font-weight: 800;
      color: var(--gold);
      margin-bottom: 6px;
      text-align: center;
    }

    .modal p {
      font-size: 13px;
      color: var(--text-muted);
      text-align: center;
      margin-bottom: 16px;
      line-height: 1.4;
    }

    .field {
      margin-bottom: 12px;
      text-align: left;
    }

    .field label {
      display: block;
      font-size: 12px;
      font-weight: 700;
      color: var(--text-muted);
      margin-bottom: 5px;
    }

    .field input,
    .field textarea {
      width: 100%;
      background: var(--charcoal-dark);
      border: 1px solid rgba(107, 88, 124, 0.7);
      border-radius: 12px;
      padding: 12px 14px;
      color: var(--text);
      font-size: 14px;
      outline: none;
    }

    .field input:focus,
    .field textarea:focus {
      border-color: var(--gold);
    }

    .admin-section {
      border-top: 1px solid rgba(255, 255, 255, 0.1);
      margin-top: 14px;
      padding-top: 14px;
    }

    .admin-row {
      display: flex;
      gap: 8px;
      margin-top: 8px;
    }

    .error-msg {
      color: #ff8e8e;
      font-size: 12px;
      margin-top: 6px;
      text-align: center;
      min-height: 16px;
    }
  </style>
</head>
<body>
  <canvas id="confettiCanvas"></canvas>

  <div class="app">
    <!-- Creator Header (Tap 5 times rapidly for hidden admin panel) -->
    <div class="profile-card" id="creatorHeader">
      <div class="avatar-ring" id="avatarContainer"></div>
      <div class="profile-info">
        <span class="badge">GIVEAWAY • Reel creator</span>
        <div class="profile-name" id="displayName">Brand local boy</div>
        <div class="profile-handle" id="displayHandle">@brand_local_boy90</div>
        <div class="profile-stats" id="displayStats">342 posts • 3,317 followers</div>
        <div class="profile-bio" id="displayBio">If you think your bad 🔥. I am your dad 😎🥰🌹❤️</div>
      </div>
    </div>

    <!-- Main Giveaway Game -->
    <div class="card">
      <div class="player-pill">
        <span>Player:</span>
        <strong id="activePlayer">@guest</strong>
      </div>

      <div class="target-box">
        <div class="target-label">Your Challenge Target</div>
        <div class="target-value">Stop exactly at <span id="targetText">3.000s</span></div>
        <div class="prize-tag" id="prizeText">Win ₹300</div>
      </div>

      <div class="timer-display" id="timerDisplay">0.000</div>

      <button class="btn btn-gold" id="actionBtn">START</button>

      <div class="result-box" id="resultBox">
        <div class="result-title" id="resultTitle"></div>
        <div class="result-desc" id="resultDesc"></div>
        <div id="claimContainer"></div>
      </div>

      <div class="status-note" id="dailyStatusNote">1 attempt per device every day.</div>
    </div>

    <!-- Top 50 Leaderboard -->
    <div class="card">
      <div class="leaderboard-header">
        <div>
          <div class="leaderboard-title">Top 50 Leaderboard</div>
          <div class="leaderboard-sub">Ranked by closest timer accuracy</div>
        </div>
        <div class="leaderboard-sub" id="entryCount">0 entries</div>
      </div>
      <div class="lb-list" id="leaderboardList"></div>
    </div>
  </div>

  <!-- Entry Popup (Username only, no follow gate) -->
  <div class="modal-backdrop open" id="entryModal">
    <div class="modal">
      <h2>Enter Giveaway</h2>
      <p>Enter your Instagram username to get your random timer challenge (1s – 5s).</p>
      <div class="field">
        <label for="usernameInput">Instagram Username</label>
        <input type="text" id="usernameInput" placeholder="e.g. rahul_sharma99" autocomplete="off" />
      </div>
      <button class="btn btn-gold" id="startGiveawayBtn">Start Giveaway</button>
      <div class="error-msg" id="entryError"></div>
    </div>
  </div>

  <!-- Hidden Admin Login Modal -->
  <div class="modal-backdrop" id="adminLoginModal">
    <div class="modal">
      <h2>Admin Access</h2>
      <p>Enter password to continue.</p>
      <div class="field">
        <input type="password" id="adminPasswordInput" placeholder="Password" />
      </div>
      <div class="admin-row">
        <button class="btn btn-secondary" id="closeAdminLoginBtn">Cancel</button>
        <button class="btn btn-gold" id="verifyAdminBtn">Unlock</button>
      </div>
      <div class="error-msg" id="adminLoginError"></div>
    </div>
  </div>

  <!-- Hidden Admin Panel Modal -->
  <div class="modal-backdrop" id="adminPanelModal">
    <div class="modal">
      <h2>Admin Panel</h2>
      <p>Manage creator profile, prize rules, and daily winner.</p>

      <div class="field">
        <label>Upload Profile Photo</label>
        <input type="file" id="photoFileInput" accept="image/*" />
      </div>
      <div class="field">
        <label>Or Profile Photo URL</label>
        <input type="text" id="photoUrlInput" placeholder="https://..." />
      </div>
      <div class="field">
        <label>Creator Name</label>
        <input type="text" id="cfgName" />
      </div>
      <div class="field">
        <label>Creator Handle</label>
        <input type="text" id="cfgHandle" />
      </div>
      <div class="field">
        <label>Stats Line</label>
        <input type="text" id="cfgStats" />
      </div>
      <div class="field">
        <label>Bio</label>
        <textarea id="cfgBio" rows="2"></textarea>
      </div>
      <div class="field">
        <label>Winner Tolerance (ms)</label>
        <input type="number" id="cfgTolerance" min="0" max="500" />
      </div>
      <div class="field">
        <label>WhatsApp Claim Number (with country code, e.g. 91XXXXXXXXXX)</label>
        <input type="text" id="cfgWhatsapp" placeholder="919876543210" />
      </div>
      <div class="field">
        <label>Manual Daily Winner Username (optional override)</label>
        <input type="text" id="cfgManualWinner" placeholder="e.g. ankit_verma" />
      </div>

      <button class="btn btn-gold" id="saveAdminBtn">Save Settings</button>

      <div class="admin-section">
        <div class="admin-row">
          <button class="btn btn-secondary" id="exportCsvBtn">Export CSV</button>
          <button class="btn btn-secondary" id="resetDeviceBtn">Reset Lock</button>
        </div>
        <div class="admin-row">
          <button class="btn btn-secondary" id="clearLbBtn">Clear List</button>
          <button class="btn btn-secondary" id="closeAdminPanelBtn">Close</button>
        </div>
      </div>
      <div class="error-msg" id="adminSaveMsg" style="color: var(--gold);"></div>
    </div>
  </div>

  <script>
    const DEFAULT_ADMIN_PASS = "@70500";
    const KEYS = {
      config: "gv_blb_config_v1",
      leaderboard: "gv_blb_leaderboard_v1",
      deviceLockPrefix: "giveaway_device_played_"
    };

    const defaultSvgAvatar = `
      <svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#6B587C"/>
            <stop offset="100%" stop-color="#2C2830"/>
          </linearGradient>
        </defs>
        <rect width="120" height="120" fill="url(#g)"/>
        <text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle"
              fill="#F3BF4C" font-size="34" font-weight="900" font-family="Arial, sans-serif">BLB</text>
      </svg>
    `;

    const defaultConfig = {
      name: "Brand local boy",
      handle: "@brand_local_boy90",
      stats: "342 posts • 3,317 followers",
      bio: "If you think your bad 🔥. I am your dad 😎🥰🌹❤️",
      photo: "",
      toleranceMs: 20,
      whatsapp: "",
      manualWinner: ""
    };

    function getTodayKey() {
      const d = new Date();
      const y = d.getFullYear();
      const m = String(d.getMonth() + 1).padStart(2, "0");
      const day = String(d.getDate()).padStart(2, "0");
      return `${KEYS.deviceLockPrefix}${y}-${m}-${day}`;
    }

    function loadConfig() {
      try {
        return { ...defaultConfig, ...JSON.parse(localStorage.getItem(KEYS.config) || "{}") };
      } catch {
        return { ...defaultConfig };
      }
    }

    function saveConfig(cfg) {
      localStorage.setItem(KEYS.config, JSON.stringify(cfg));
    }

    function loadLeaderboard() {
      try {
        const list = JSON.parse(localStorage.getItem(KEYS.leaderboard) || "[]");
        if (list.length > 0) return list;
      } catch {}
      return [
        { username: "rohit_kumar_07", target: 3, stopped: 3.018, diffMs: 18, prize: 300, isWinner: true, date: "Sample" },
        { username: "amit_raj_99", target: 2, stopped: 2.041, diffMs: 41, prize: 200, isWinner: false, date: "Sample" },
        { username: "priya_singh_21", target: 5, stopped: 4.932, diffMs: 68, prize: 500, isWinner: false, date: "Sample" }
      ];
    }

    function saveLeaderboard(list) {
      localStorage.setItem(KEYS.leaderboard, JSON.stringify(list));
    }

    let config = loadConfig();
    let currentPlayer = "";
    let targetSeconds = Math.floor(Math.random() * 5) + 1; // 1 to 5 only
    let prizeAmount = targetSeconds * 100;
    let isRunning = false;
    let hasPlayedToday = false;
    let startTime = 0;
    let rafId = null;

    // UI Elements
    const avatarContainer = document.getElementById("avatarContainer");
    const displayName = document.getElementById("displayName");
    const displayHandle = document.getElementById("displayHandle");
    const displayStats = document.getElementById("displayStats");
    const displayBio = document.getElementById("displayBio");

    const activePlayerEl = document.getElementById("activePlayer");
    const targetTextEl = document.getElementById("targetText");
    const prizeTextEl = document.getElementById("prizeText");
    const timerDisplayEl = document.getElementById("timerDisplay");
    const actionBtn = document.getElementById("actionBtn");
    const resultBox = document.getElementById("resultBox");
    const resultTitle = document.getElementById("resultTitle");
    const resultDesc = document.getElementById("resultDesc");
    const claimContainer = document.getElementById("claimContainer");
    const dailyStatusNote = document.getElementById("dailyStatusNote");

    const entryModal = document.getElementById("entryModal");
    const usernameInput = document.getElementById("usernameInput");
    const startGiveawayBtn = document.getElementById("startGiveawayBtn");
    const entryError = document.getElementById("entryError");

    const leaderboardList = document.getElementById("leaderboardList");
    const entryCount = document.getElementById("entryCount");

    function applyConfigUI() {
      displayName.textContent = config.name;
      displayHandle.textContent = config.handle;
      displayStats.textContent = config.stats;
      displayBio.textContent = config.bio;
      if (config.photo) {
        avatarContainer.innerHTML = `<img src="${config.photo}" alt="Creator" />`;
      } else {
        avatarContainer.innerHTML = defaultSvgAvatar;
      }
    }

    function updateTargetUI() {
      targetTextEl.textContent = `${targetSeconds}.000s`;
      prizeTextEl.textContent = `Win ₹${prizeAmount}`;
    }

    function renderLeaderboard() {
      const list = loadLeaderboard()
        .sort((a, b) => a.diffMs - b.diffMs)
        .slice(0, 50);

      entryCount.textContent = `${list.length} entries`;
      leaderboardList.innerHTML = list.map((item, idx) => `
        <div class="lb-item ${item.isWinner ? "winner" : ""}">
          <div class="lb-left">
            <div class="lb-rank">${idx + 1}</div>
            <div class="lb-name">@${item.username.replace(/^@/, "")} ${item.isWinner ? "🏆" : ""}</div>
          </div>
          <div class="lb-right">
            ${Number(item.stopped).toFixed(3)}s / ${item.target}.000s
            <span class="lb-diff">off by ${item.diffMs}ms • ₹${item.prize}</span>
          </div>
        </div>
      `).join("");
    }

    function checkDailyLock() {
      const saved = localStorage.getItem(getTodayKey());
      if (saved) {
        try {
          const data = JSON.parse(saved);
          hasPlayedToday = true;
          currentPlayer = data.username;
          targetSeconds = data.target;
          prizeAmount = data.prize;
          activePlayerEl.textContent = `@${currentPlayer}`;
          updateTargetUI();
          timerDisplayEl.textContent = Number(data.stopped).toFixed(3);
          actionBtn.disabled = true;
          actionBtn.textContent = "COME BACK TOMORROW";
          dailyStatusNote.textContent = "This device has already played today.";
          showResult(data.isWinner, data.stopped, data.diffMs, data.target, data.prize);
          entryModal.classList.remove("open");
        } catch {}
      }
    }

    function showResult(isWinner, stopped, diffMs, target, prize) {
      resultBox.classList.add("show");
      claimContainer.innerHTML = "";
      if (isWinner) {
        resultTitle.textContent = `🎉 WINNER! You won ₹${prize}`;
        resultTitle.style.color = "var(--gold)";
        resultDesc.textContent = `Stopped at ${stopped.toFixed(3)}s (Target: ${target}.000s, off by ${diffMs}ms).`;
        launchConfetti();
        if (config.whatsapp) {
          const num = config.whatsapp.replace(/\D/g, "");
          const msg = encodeURIComponent(
            `Hi ${config.handle}! I won the giveaway challenge.
Username: @${currentPlayer}
Target: ${target}.000s
Stopped: ${stopped.toFixed(3)}s
Prize: ₹${prize}`
          );
          claimContainer.innerHTML = `<a class="whatsapp-btn" target="_blank" href="https://wa.me/${num}?text=${msg}">Claim Prize on WhatsApp</a>`;
        }
      } else {
        resultTitle.textContent = "So close! Better luck tomorrow.";
        resultTitle.style.color = "var(--text)";
        resultDesc.textContent = `Stopped at ${stopped.toFixed(3)}s (Target: ${target}.000s, off by ${diffMs}ms).`;
      }
    }

    // Entry button
    startGiveawayBtn.addEventListener("click", () => {
      const raw = usernameInput.value.trim().replace(/^@/, "");
      if (!raw || raw.length < 2) {
        entryError.textContent = "Please enter a valid Instagram username.";
        return;
      }
      entryError.textContent = "";
      currentPlayer = raw;
      activePlayerEl.textContent = `@${currentPlayer}`;
      targetSeconds = Math.floor(Math.random() * 5) + 1;
      prizeAmount = targetSeconds * 100;
      updateTargetUI();
      entryModal.classList.remove("open");
    });

    usernameInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter") startGiveawayBtn.click();
    });

    // Timer loop
    function tick() {
      if (!isRunning) return;
      const elapsed = (performance.now() - startTime) / 1000;
      timerDisplayEl.textContent = elapsed.toFixed(3);
      rafId = requestAnimationFrame(tick);
    }

    actionBtn.addEventListener("click", () => {
      if (hasPlayedToday) return;
      if (!currentPlayer) {
        entryModal.classList.add("open");
        return;
      }

      if (!isRunning) {
        isRunning = true;
        startTime = performance.now();
        actionBtn.textContent = "STOP";
        actionBtn.classList.remove("btn-gold");
        actionBtn.classList.add("btn-stop");
        resultBox.classList.remove("show");
        tick();
      } else {
        isRunning = false;
        cancelAnimationFrame(rafId);
        const stopped = (performance.now() - startTime) / 1000;
        timerDisplayEl.textContent = stopped.toFixed(3);
        const diffMs = Math.round(Math.abs(stopped - targetSeconds) * 1000);

        const manual = (config.manualWinner || "").trim().replace(/^@/, "").toLowerCase();
        const isManualWin = manual && manual === currentPlayer.toLowerCase();
        const isWinner = isManualWin || diffMs <= Number(config.toleranceMs || 20);

        const record = {
          username: currentPlayer,
          target: targetSeconds,
          stopped: Number(stopped.toFixed(3)),
          diffMs,
          prize: prizeAmount,
          isWinner,
          date: new Date().toISOString()
        };

        hasPlayedToday = true;
        localStorage.setItem(getTodayKey(), JSON.stringify(record));

        // Save to leaderboard (strip sample rows on first real entry)
        let list = [];
        try {
          list = JSON.parse(localStorage.getItem(KEYS.leaderboard) || "[]");
        } catch {}
        list.push(record);
        saveLeaderboard(list);
        renderLeaderboard();

        actionBtn.disabled = true;
        actionBtn.textContent = "COME BACK TOMORROW";
        actionBtn.classList.remove("btn-stop");
        actionBtn.classList.add("btn-gold");
        dailyStatusNote.textContent = "This device has already played today.";
        showResult(isWinner, stopped, diffMs, targetSeconds, prizeAmount);
      }
    });

    // Hidden Admin Trigger (5 rapid taps on Creator Profile Header)
    let tapCount = 0;
    let tapTimer = null;
    const creatorHeader = document.getElementById("creatorHeader");
    const adminLoginModal = document.getElementById("adminLoginModal");
    const adminPanelModal = document.getElementById("adminPanelModal");
    const adminPasswordInput = document.getElementById("adminPasswordInput");
    const adminLoginError = document.getElementById("adminLoginError");

    creatorHeader.addEventListener("click", () => {
      tapCount++;
      clearTimeout(tapTimer);
      tapTimer = setTimeout(() => { tapCount = 0; }, 2500);
      if (tapCount >= 5) {
        tapCount = 0;
        adminPasswordInput.value = "";
        adminLoginError.textContent = "";
        adminLoginModal.classList.add("open");
      }
    });

    document.getElementById("closeAdminLoginBtn").addEventListener("click", () => {
      adminLoginModal.classList.remove("open");
    });

    document.getElementById("verifyAdminBtn").addEventListener("click", () => {
      if (adminPasswordInput.value === DEFAULT_ADMIN_PASS) {
        adminLoginModal.classList.remove("open");
        populateAdminPanel();
        adminPanelModal.classList.add("open");
      } else {
        adminLoginError.textContent = "Incorrect password.";
      }
    });

    function populateAdminPanel() {
      document.getElementById("photoUrlInput").value = config.photo.startsWith("data:") ? "" : config.photo;
      document.getElementById("cfgName").value = config.name;
      document.getElementById("cfgHandle").value = config.handle;
      document.getElementById("cfgStats").value = config.stats;
      document.getElementById("cfgBio").value = config.bio;
      document.getElementById("cfgTolerance").value = config.toleranceMs;
      document.getElementById("cfgWhatsapp").value = config.whatsapp;
      document.getElementById("cfgManualWinner").value = config.manualWinner;
      document.getElementById("adminSaveMsg").textContent = "";
    }

    document.getElementById("photoFileInput").addEventListener("change", (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        config.photo = reader.result;
        document.getElementById("adminSaveMsg").textContent = "Photo loaded! Tap Save Settings.";
      };
      reader.readAsDataURL(file);
    });

    document.getElementById("saveAdminBtn").addEventListener("click", () => {
      const urlVal = document.getElementById("photoUrlInput").value.trim();
      if (urlVal) config.photo = urlVal;
      config.name = document.getElementById("cfgName").value.trim() || defaultConfig.name;
      config.handle = document.getElementById("cfgHandle").value.trim() || defaultConfig.handle;
      config.stats = document.getElementById("cfgStats").value.trim() || defaultConfig.stats;
      config.bio = document.getElementById("cfgBio").value.trim();
      config.toleranceMs = Number(document.getElementById("cfgTolerance").value) || 20;
      config.whatsapp = document.getElementById("cfgWhatsapp").value.trim();
      config.manualWinner = document.getElementById("cfgManualWinner").value.trim();
      saveConfig(config);
      applyConfigUI();
      document.getElementById("adminSaveMsg").textContent = "Settings saved!";
    });

    document.getElementById("exportCsvBtn").addEventListener("click", () => {
      const list = loadLeaderboard();
      const rows = [["Rank", "Username", "Target(s)", "Stopped(s)", "Diff(ms)", "Prize(INR)", "Winner", "Date"]];
      list.sort((a, b) => a.diffMs - b.diffMs).forEach((r, i) => {
        rows.push([i + 1, r.username, r.target, r.stopped, r.diffMs, r.prize, r.isWinner ? "Yes" : "No", r.date]);
      });
      const csv = rows.map(r => r.map(v => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\n");
      const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "giveaway_usernames.csv";
      a.click();
    });

    document.getElementById("resetDeviceBtn").addEventListener("click", () => {
      localStorage.removeItem(getTodayKey());
      location.reload();
    });

    document.getElementById("clearLbBtn").addEventListener("click", () => {
      localStorage.removeItem(KEYS.leaderboard);
      renderLeaderboard();
      document.getElementById("adminSaveMsg").textContent = "Leaderboard cleared.";
    });

    document.getElementById("closeAdminPanelBtn").addEventListener("click", () => {
      adminPanelModal.classList.remove("open");
    });

    // Confetti Effect
    function launchConfetti() {
      const canvas = document.getElementById("confettiCanvas");
      const ctx = canvas.getContext("2d");
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      const colors = ["#F3BF4C", "#6B587C", "#FFFFFF", "#D49E2A"];
      const pieces = Array.from({ length: 110 }, () => ({
        x: Math.random() * canvas.width,
        y: Math.random() * -canvas.height,
        r: Math.random() * 6 + 4,
        d: Math.random() * 4 + 2,
        c: colors[Math.floor(Math.random() * colors.length)]
      }));
      let frame = 0;
      function draw() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        pieces.forEach(p => {
          ctx.fillStyle = p.c;
          ctx.fillRect(p.x, p.y, p.r, p.r * 1.4);
          p.y += p.d;
          p.x += Math.sin(frame / 15 + p.r) * 1.2;
        });
        frame++;
        if (frame < 220) requestAnimationFrame(draw);
        else ctx.clearRect(0, 0, canvas.width, canvas.height);
      }
      draw();
    }

    // Init
    applyConfigUI();
    updateTargetUI();
    renderLeaderboard();
    checkDailyLock();
  </script>
</body>
</html>"""

@app.route("/")
def home():
    return Response(HTML_CONTENT, mimetype="text/html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
